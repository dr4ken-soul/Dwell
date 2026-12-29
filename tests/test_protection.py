#!/usr/bin/env python3
"""Unit tests: duplicate-drop protection, unreadable state, connector failure.

Covers BUILD_GUIDE Step 4 tests:
- duplicate: same film version dropped twice -> one active check, no double analysis
- unreadable: unsupported/corrupt file -> named unreadable state, never a partial verdict
- connector: unavailable connector -> named state, nothing crashes
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agent.intake import load_seen, poll_once, save_seen  # noqa: E402
from agent.runner import run_check  # noqa: E402
from agent.store import Store  # noqa: E402


class FakeConnector:
    """Stands in for BoxConnector with a fixed folder listing."""

    def __init__(self, entries):
        self.entries = entries
        self.watched_folder = "0"
        self._calls = 0

    def available(self):
        return True

    def find_films(self):
        self._calls += 1
        return list(self.entries)


def test_duplicate_drop():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        store = Store(td / "dwell.db")
        data_dir = td / "data"
        gif = [{"id": "11", "name": "launch.mp4", "sha1": "aaa", "modified_at": "1"}]
        # first poll starts one check
        res = poll_once(store, data_dir, connector=FakeConnector(gif))
        assert res["state"] == "polled", res
        started = [x for x in res["new"] if x["state"] == "started"]
        assert len(started) == 1, started
        # same version seen again: no new check (seen id)
        res = poll_once(store, data_dir, connector=FakeConnector(gif))
        assert len([x for x in res["new"] if x["state"] == "started"]) == 0, res
        # a different version of the same film while the first is still active:
        # duplicate_running, never a second active check
        gif2 = [{"id": "12", "name": "launch.mp4", "sha1": "bbb", "modified_at": "2"}]
        res = poll_once(store, data_dir, connector=FakeConnector(gif2))
        assert len([x for x in res["new"] if x["state"] == "started"]) == 0, res
        assert any(x["state"] == "duplicate_running" for x in res["new"]), res
        active = store.active_check_for_film("launch.mp4")
        assert active is not None
        assert active.check_id == started[0]["check_id"]
        # after the check finishes, a new version starts a new check
        store.finish_check(active.check_id, "verdict ready", "2026-12-29T00:00:00+00:00")
        res = poll_once(store, data_dir, connector=FakeConnector(gif2))
        assert len([x for x in res["new"] if x["state"] == "started"]) == 1, res
        # seen file persists
        seen = load_seen(data_dir)
        assert any(k.startswith("11:") for k in seen)
    return "duplicate drop: ok"


def test_connector_unavailable():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        store = Store(td / "dwell.db")
        res = poll_once(store, td / "data", connector=None)
        assert res["state"] == "connector_unavailable", res
        assert "message" in res
    return "connector unavailable: ok"


def test_unreadable_format():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        store = Store(td / "dwell.db")
        bad = td / "notes.txt"
        bad.write_text("not a film")
        store.create_check("chk-bad", "notes.txt", stage="analysing: extracting frames")
        out = run_check(store, "chk-bad", bad, td / "evidence")
        assert out["state"] == "unreadable", out
        row = store.get_check("chk-bad")
        assert row.state == "unreadable", row
        assert row.finished_at, "unreadable check must be finalised, not left analysing"
        assert len(store.findings_for_check("chk-bad")) == 0
    return "unreadable format: ok"


def test_unreadable_corrupt_media():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        store = Store(td / "dwell.db")
        bad = td / "broken.mp4"
        bad.write_bytes(b"\x00\x01\x02 not a real mp4 at all")
        store.create_check("chk-corrupt", "broken.mp4", stage="analysing: extracting frames")
        out = run_check(store, "chk-corrupt", bad, td / "evidence")
        assert out["state"] == "unreadable", out
        row = store.get_check("chk-corrupt")
        assert row.state == "unreadable"
        assert len(store.findings_for_check("chk-corrupt")) == 0
    return "unreadable corrupt media: ok"


def main():
    results = []
    for fn in (test_duplicate_drop, test_connector_unavailable,
               test_unreadable_format, test_unreadable_corrupt_media):
        results.append(fn())
        print("PASS", results[-1])
    print(json.dumps({"result": "pass", "tests": results}))


if __name__ == "__main__":
    main()
