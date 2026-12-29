"""Box intake watcher: detect new films, start exactly one check per film version.

Records seen Box file ids; a duplicate drop of the same version joins or
refuses with the running check named, never double analysis. Connector
failure pauses intake with state kept (approved, Gate 4).
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional

from .box import BoxConnector, BoxError
from .store import Store


def new_check_id() -> str:
    return f"chk-{uuid.uuid4().hex[:12]}"


def seen_ids_path(data_dir: Path) -> Path:
    return data_dir / "seen_box_ids.json"


def load_seen(data_dir: Path) -> dict:
    p = seen_ids_path(data_dir)
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            return {}
    return {}


def save_seen(data_dir: Path, seen: dict) -> None:
    data_dir.mkdir(parents=True, exist_ok=True)
    seen_ids_path(data_dir).write_text(json.dumps(seen, indent=2))


def poll_once(store: Store, data_dir: Path, connector: Optional[BoxConnector] = None) -> dict:
    """Poll the watched Box folder once. Returns a named result state."""
    connector = connector or BoxConnector()
    if not connector.available():
        return {"state": "connector_unavailable",
                "message": "Box is not connected yet. Finish setup, then poll again."}
    try:
        films = connector.find_films()
    except BoxError as exc:
        return {"state": "connector_failure", "message": exc.message}
    seen = load_seen(data_dir)
    started = []
    for entry in films:
        key = f"{entry['id']}:{entry.get('sha1', entry.get('modified_at', ''))}"
        if key in seen:
            continue
        # duplicate protection: one active check per film version
        active = store.active_check_for_film(entry["name"])
        if active is not None:
            started.append({"state": "duplicate_running", "check_id": active.check_id,
                            "message": f"A check is already running for {entry['name']}."})
            continue
        check_id = new_check_id()
        store.create_check(check_id, entry["name"], stage="analysing: downloading film")
        seen[key] = check_id
        started.append({"state": "started", "check_id": check_id, "film": entry["name"],
                        "box_file_id": entry["id"]})
    save_seen(data_dir, seen)
    return {"state": "polled", "new": started, "count": len(started)}
