"""Check runner: one film -> stored check with named stages.

Deterministic pipeline only: measure (FFmpeg + Tesseract), verdict rules,
store, frame evidence, report write-back. Runs in-process; leaving the bench
page does not cancel a check because work is on the server side.
"""

from __future__ import annotations

import json
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from .measure import analyse_film, SUPPORTED_EXTENSIONS
from .report import build_report_data, persist_result, write_back
from .store import HistoryEntry, Store

STAGES = [
    "analysing: downloading film",
    "analysing: extracting frames",
    "analysing: reading text from frames",
    "analysing: measuring dwell and crops",
    "analysing: writing verdict",
]


def new_share_id() -> str:
    return uuid.uuid4().hex[:16]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def run_check(store: Store, check_id: str, film_path: Path, evidence_root: Path,
              sample: bool = False, connector=None) -> dict:
    """Run the full deterministic check for an existing check row.

    Returns the stored report dict with an extra writeback status.
    """
    check = store.get_check(check_id)
    if check is None:
        raise KeyError(f"check {check_id} not found")

    evidence_dir = evidence_root / check_id
    evidence_dir.mkdir(parents=True, exist_ok=True)

    if film_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        store.update_stage(check_id, "unreadable: unsupported format")
        store.finish_check(check_id, "unreadable", _utc_now())
        store.add_history_entry(HistoryEntry(check_id, check.film_name, _utc_now(),
                                              json.dumps({"pass": 0, "caution": 0, "fail": 0, "uncertain": 0}),
                                              sample))
        return {"state": "unreadable",
                "message": f"Unreadable film. {film_path.suffix} is not a supported export."}

    store.update_stage(check_id, "analysing: extracting frames")
    result = analyse_film(film_path, keep_dir=evidence_dir)

    if result.unreadable:
        store.update_stage(check_id, "unreadable: " + (result.error or "film could not be read"))
        store.finish_check(check_id, "unreadable", _utc_now())
        store.add_history_entry(HistoryEntry(check_id, check.film_name, _utc_now(),
                                              json.dumps({"pass": 0, "caution": 0, "fail": 0, "uncertain": 0}),
                                              sample))
        return {"state": "unreadable", "message": result.error or "Film could not be read."}

    store.update_stage(check_id, "analysing: measuring dwell and crops")
    data = persist_result(store, check_id, result, sample=sample, evidence_dir=evidence_dir)

    store.update_stage(check_id, "analysing: writing verdict")
    share_id = new_share_id()
    finished = _utc_now()
    store.finish_check(check_id, "verdict ready", finished, share_id=share_id)
    # rewrite the history entry with the finished time (persist_result used "")
    store.add_history_entry(HistoryEntry(check_id, result.film_name, finished,
                                          json.dumps(data["summary"]["counts"]), sample))

    data["share_id"] = share_id
    data["state"] = "verdict ready"
    data["finished_at"] = finished

    share_url = f"/r/{share_id}"
    wb = write_back(store, check_id, data, share_url, connector=connector)
    data["writeback"] = wb
    (evidence_dir / "report.json").write_text(json.dumps(data, indent=2))
    # film is forgotten after processing (approved, Gate 1)
    try:
        film_path.unlink()
    except Exception:
        pass
    return data
