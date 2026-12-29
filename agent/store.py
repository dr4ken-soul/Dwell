"""SQLite check history store — Dwell agent's persistence layer.

Tables: checks, cards, findings, frame evidence, history entries,
conversation messages, setup state. One active check per film version.
Film file itself is forgotten after processing; only check history stays.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class CardRow:
    card_id: str
    text: str
    word_count: int
    first_seen_seconds: float
    last_seen_seconds: float
    dwell_seconds: float
    required_seconds: float
    bounding_box: str  # JSON
    ocr_confidence: float


@dataclass
class FindingRow:
    finding_id: str
    card_id: str
    kind: str
    verdict: str
    measured_value: str
    required_value: str
    fix_text: str
    crop_survival: str  # JSON


@dataclass
class CheckRow:
    check_id: str
    film_name: str
    state: str
    stage: str
    started_at: str
    finished_at: Optional[str]
    supersedes_check_id: Optional[str]
    share_id: Optional[str]
    sample: bool


@dataclass
class HistoryEntry:
    check_id: str
    film_name: str
    finished_at: Optional[str]
    verdict_counts: str  # JSON counts dict
    sample: bool


class Store:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(db_path))
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            PRAGMA journal_mode=WAL;
            PRAGMA foreign_keys=ON;

            CREATE TABLE IF NOT EXISTS checks (
                check_id TEXT PRIMARY KEY,
                film_name TEXT NOT NULL,
                state TEXT NOT NULL DEFAULT 'waiting',
                stage TEXT NOT NULL DEFAULT '',
                started_at TEXT NOT NULL,
                finished_at TEXT,
                supersedes_check_id TEXT,
                share_id TEXT,
                sample INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS cards (
                card_id TEXT PRIMARY KEY,
                check_id TEXT NOT NULL REFERENCES checks(check_id) ON DELETE CASCADE,
                text TEXT NOT NULL,
                word_count INTEGER NOT NULL,
                first_seen_seconds REAL NOT NULL,
                last_seen_seconds REAL NOT NULL,
                dwell_seconds REAL NOT NULL,
                required_seconds REAL NOT NULL,
                bounding_box TEXT NOT NULL,
                ocr_confidence REAL NOT NULL
            );

            CREATE TABLE IF NOT EXISTS findings (
                finding_id TEXT PRIMARY KEY,
                card_id TEXT NOT NULL REFERENCES cards(card_id) ON DELETE CASCADE,
                kind TEXT NOT NULL,
                verdict TEXT NOT NULL,
                measured_value TEXT NOT NULL,
                required_value TEXT NOT NULL,
                fix_text TEXT NOT NULL,
                crop_survival TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS frame_evidence (
                finding_id TEXT NOT NULL REFERENCES findings(finding_id) ON DELETE CASCADE,
                timestamp_seconds REAL NOT NULL,
                image_reference TEXT NOT NULL,
                PRIMARY KEY (finding_id, timestamp_seconds)
            );

            CREATE TABLE IF NOT EXISTS history_entries (
                check_id TEXT PRIMARY KEY REFERENCES checks(check_id) ON DELETE CASCADE,
                film_name TEXT NOT NULL,
                finished_at TEXT,
                verdict_counts TEXT NOT NULL,
                sample INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS conversation_messages (
                message_id TEXT PRIMARY KEY,
                check_id TEXT NOT NULL REFERENCES checks(check_id) ON DELETE CASCADE,
                finding_id TEXT,
                role TEXT NOT NULL,
                text TEXT NOT NULL,
                cited_values TEXT NOT NULL DEFAULT '[]',
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS setup_state (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                step TEXT NOT NULL DEFAULT 'connect-box',
                box_folder_id TEXT,
                completed_at TEXT
            );

            CREATE INDEX IF NOT EXISTS idx_cards_check ON cards(check_id);
            CREATE INDEX IF NOT EXISTS idx_findings_card ON findings(card_id);
            CREATE INDEX IF NOT EXISTS idx_checks_state ON checks(state);
            CREATE INDEX IF NOT EXISTS idx_checks_share ON checks(share_id);
            CREATE INDEX IF NOT EXISTS idx_history_finished ON history_entries(finished_at);
            """
        )
        self._conn.commit()

    # ---- checks -----------------------------------------------------

    def create_check(
        self,
        check_id: str,
        film_name: str,
        stage: str = "waiting for film",
        supersedes_check_id: Optional[str] = None,
        share_id: Optional[str] = None,
        sample: bool = False,
    ) -> CheckRow:
        from datetime import datetime

        now = datetime.utcnow().isoformat()
        self._conn.execute(
            """
            INSERT INTO checks (check_id, film_name, state, stage, started_at,
                                supersedes_check_id, share_id, sample)
            VALUES (?, ?, 'analysing', ?, ?, ?, ?, ?)
            """,
            (check_id, film_name, stage, now, supersedes_check_id, share_id,
             1 if sample else 0),
        )
        self._conn.commit()
        return self.get_check(check_id)

    def get_check(self, check_id: str) -> Optional[CheckRow]:
        row = self._conn.execute(
            "SELECT * FROM checks WHERE check_id = ?", (check_id,)
        ).fetchone()
        if not row:
            return None
        return CheckRow(
            check_id=row["check_id"],
            film_name=row["film_name"],
            state=row["state"],
            stage=row["stage"],
            started_at=row["started_at"],
            finished_at=row["finished_at"],
            supersedes_check_id=row["supersedes_check_id"],
            share_id=row["share_id"],
            sample=bool(row["sample"]),
        )

    def get_check_by_share(self, share_id: str) -> Optional[CheckRow]:
        row = self._conn.execute(
            "SELECT * FROM checks WHERE share_id = ?", (share_id,)
        ).fetchone()
        if not row:
            return None
        return CheckRow(
            check_id=row["check_id"],
            film_name=row["film_name"],
            state=row["state"],
            stage=row["stage"],
            started_at=row["started_at"],
            finished_at=row["finished_at"],
            supersedes_check_id=row["supersedes_check_id"],
            share_id=row["share_id"],
            sample=bool(row["sample"]),
        )

    def active_check_for_film(self, film_name: str) -> Optional[CheckRow]:
        row = self._conn.execute(
            """
            SELECT * FROM checks
            WHERE film_name = ? AND state IN ('waiting for film', 'analysing')
            ORDER BY started_at DESC LIMIT 1
            """,
            (film_name,),
        ).fetchone()
        if not row:
            return None
        return CheckRow(
            check_id=row["check_id"],
            film_name=row["film_name"],
            state=row["state"],
            stage=row["stage"],
            started_at=row["started_at"],
            finished_at=row["finished_at"],
            supersedes_check_id=row["supersedes_check_id"],
            share_id=row["share_id"],
            sample=bool(row["sample"]),
        )

    def update_stage(self, check_id: str, stage: str) -> None:
        self._conn.execute(
            "UPDATE checks SET stage = ? WHERE check_id = ?", (stage, check_id)
        )
        self._conn.commit()

    def finish_check(
        self,
        check_id: str,
        state: str,
        finished_at: str,
        share_id: Optional[str] = None,
    ) -> None:
        if share_id:
            self._conn.execute(
                "UPDATE checks SET state = ?, finished_at = ?, share_id = ? WHERE check_id = ?",
                (state, finished_at, share_id, check_id),
            )
        else:
            self._conn.execute(
                "UPDATE checks SET state = ?, finished_at = ? WHERE check_id = ?",
                (state, finished_at, check_id),
            )
        self._conn.commit()

    # ---- cards ------------------------------------------------------

    def add_card(self, card: CardRow) -> None:
        self._conn.execute(
            """
            INSERT INTO cards (card_id, check_id, text, word_count,
                               first_seen_seconds, last_seen_seconds,
                               dwell_seconds, required_seconds, bounding_box,
                               ocr_confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                card.card_id,
                card.check_id if hasattr(card, "check_id") else "",
                card.text,
                card.word_count,
                card.first_seen_seconds,
                card.last_seen_seconds,
                card.dwell_seconds,
                card.required_seconds,
                card.bounding_box,
                card.ocr_confidence,
            ),
        )
        self._conn.commit()

    def add_card_to_check(
        self,
        check_id: str,
        card_id: str,
        text: str,
        word_count: int,
        first_seen_seconds: float,
        last_seen_seconds: float,
        dwell_seconds: float,
        required_seconds: float,
        bounding_box: str,
        ocr_confidence: float,
    ) -> None:
        self._conn.execute(
            """
            INSERT INTO cards (card_id, check_id, text, word_count,
                               first_seen_seconds, last_seen_seconds,
                               dwell_seconds, required_seconds, bounding_box,
                               ocr_confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                card_id,
                check_id,
                text,
                word_count,
                first_seen_seconds,
                last_seen_seconds,
                dwell_seconds,
                required_seconds,
                bounding_box,
                ocr_confidence,
            ),
        )
        self._conn.commit()

    def cards_for_check(self, check_id: str) -> list[CardRow]:
        rows = self._conn.execute(
            "SELECT * FROM cards WHERE check_id = ? ORDER BY card_id",
            (check_id,),
        ).fetchall()
        return [CardRow(**dict(r)) for r in rows]

    # ---- findings ---------------------------------------------------

    def add_finding(self, finding: FindingRow) -> None:
        self._conn.execute(
            """
            INSERT INTO findings (finding_id, card_id, kind, verdict,
                                  measured_value, required_value, fix_text,
                                  crop_survival)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                finding.finding_id,
                finding.card_id,
                finding.kind,
                finding.verdict,
                finding.measured_value,
                finding.required_value,
                finding.fix_text,
                finding.crop_survival,
            ),
        )
        self._conn.commit()

    def findings_for_check(self, check_id: str) -> list[FindingRow]:
        rows = self._conn.execute(
            """
            SELECT f.* FROM findings f
            JOIN cards c ON f.card_id = c.card_id
            WHERE c.check_id = ?
            ORDER BY
                CASE f.verdict WHEN 'fail' THEN 0 WHEN 'caution' THEN 1
                             WHEN 'uncertain' THEN 2 WHEN 'pass' THEN 3 END,
                f.finding_id
            """,
            (check_id,),
        ).fetchall()
        return [FindingRow(**dict(r)) for r in rows]

    # ---- frame evidence ---------------------------------------------

    def add_frame_evidence(self, finding_id: str, timestamp: float, image_ref: str) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO frame_evidence (finding_id, timestamp_seconds, image_reference)
            VALUES (?, ?, ?)
            """,
            (finding_id, timestamp, image_ref),
        )
        self._conn.commit()

    def frame_evidence_for_finding(self, finding_id: str) -> list[dict]:
        rows = self._conn.execute(
            "SELECT timestamp_seconds, image_reference FROM frame_evidence WHERE finding_id = ? ORDER BY timestamp_seconds",
            (finding_id,),
        ).fetchall()
        return [{"timestamp_seconds": r["timestamp_seconds"], "image_reference": r["image_reference"]} for r in rows]

    # ---- history ----------------------------------------------------

    def add_history_entry(self, entry: HistoryEntry) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO history_entries (check_id, film_name, finished_at, verdict_counts, sample)
            VALUES (?, ?, ?, ?, ?)
            """,
            (entry.check_id, entry.film_name, entry.finished_at, entry.verdict_counts, 1 if entry.sample else 0),
        )
        self._conn.commit()

    def history(self, sample_only: Optional[bool] = None) -> list[HistoryEntry]:
        query = "SELECT * FROM history_entries"
        params: list = []
        if sample_only is not None:
            query += " WHERE sample = ?"
            params.append(1 if sample_only else 0)
        query += " ORDER BY finished_at DESC"
        rows = self._conn.execute(query, params).fetchall()
        return [HistoryEntry(**dict(r)) for r in rows]

    # ---- conversation -----------------------------------------------

    def add_message(self, check_id: str, finding_id: Optional[str], role: str, text: str, cited_values: str = "[]") -> None:
        import uuid
        message_id = f"msg-{uuid.uuid4().hex[:12]}"
        self._conn.execute(
            """
            INSERT INTO conversation_messages (message_id, check_id, finding_id, role, text, cited_values)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (message_id, check_id, finding_id, role, text, cited_values),
        )
        self._conn.commit()

    def messages_for_check(self, check_id: str, finding_id: Optional[str] = None) -> list[dict]:
        if finding_id:
            rows = self._conn.execute(
                "SELECT * FROM conversation_messages WHERE check_id = ? AND finding_id = ? ORDER BY created_at",
                (check_id, finding_id),
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT * FROM conversation_messages WHERE check_id = ? ORDER BY created_at",
                (check_id,),
            ).fetchall()
        return [dict(r) for r in rows]

    # ---- setup ------------------------------------------------------

    def get_setup(self) -> Optional[dict]:
        row = self._conn.execute("SELECT * FROM setup_state WHERE id = 1").fetchone()
        if not row:
            return None
        return dict(row)

    def set_setup_step(self, step: str, box_folder_id: Optional[str] = None, completed_at: Optional[str] = None) -> None:
        self._conn.execute(
            """
            INSERT INTO setup_state (id, step, box_folder_id, completed_at)
            VALUES (1, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET step = excluded.step,
                                          box_folder_id = COALESCE(excluded.box_folder_id, setup_state.box_folder_id),
                                          completed_at = COALESCE(excluded.completed_at, setup_state.completed_at)
            """,
            (step, box_folder_id, completed_at),
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()
