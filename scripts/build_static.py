#!/usr/bin/env python3
"""Build the static data layer for the bench (used by Vercel and the host).

Reads sample/report.json (real pipeline output) and writes:
  web/data/report.json    full report
  web/data/bench.json     bench list (labelled sample)
  web/data/history.json   history entries (labelled sample)
  web/data/setup.json     setup state
  web/data/findings/<id>.json  per-finding payload with frame path
  web/sample/frames/...   copies of the evidence + hero frames for static serving
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "sample"
WEB = ROOT / "web"
DATA = WEB / "data"


def main() -> None:
    report = json.loads((SAMPLE / "report.json").read_text())
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "findings").mkdir(parents=True, exist_ok=True)

    # rewrite frame sources to the static web root
    frames_dst = WEB / "sample" / "frames"
    if frames_dst.exists():
        shutil.rmtree(frames_dst)
    shutil.copytree(SAMPLE / "frames", frames_dst)

    for h in report.get("hero_frames", []):
        h["src"] = h["src"].replace("/sample/frames/", "/sample/frames/")

    report_out = dict(report)
    report_out["share_id"] = report.get("share_id", "sample")
    (DATA / "report.json").write_text(json.dumps(report_out, indent=2))

    bench = [{
        "check_id": report_out.get("share_id", "sample"),
        "film": report_out.get("film", {}).get("name", "sample film"),
        "sample": True,
        "state": report_out.get("state", "verdict ready"),
        "summary": report_out.get("summary", {"counts": {}}),
        "findings": report_out.get("findings", []),
        "hero_frames": report_out.get("hero_frames", []),
        "cards": report_out.get("cards", []),
        "share_id": report_out.get("share_id", "sample"),
    }]
    (DATA / "bench.json").write_text(json.dumps(bench, indent=2))

    history = [{
        "check_id": report_out.get("share_id", "sample"),
        "film_name": report_out.get("film", {}).get("name", "sample film"),
        "finished_at": report_out.get("finished_at"),
        "verdict_counts": report_out.get("summary", {}).get("counts", {}),
        "sample": True,
    }]
    (DATA / "history.json").write_text(json.dumps(history, indent=2))

    setup = {
        "step": "connect-box",
        "box_folder_id": None,
        "completed_at": None,
        "note": "Labelled sample review. Box is not connected in this environment; "
                "set BOX_CLIENT_ID, BOX_CLIENT_SECRET, BOX_REFRESH_TOKEN and "
                "BOX_WATCHED_FOLDER_ID to finish live setup.",
        "connectors": {"box": False, "gemini": False},
    }
    (DATA / "setup.json").write_text(json.dumps(setup, indent=2))

    for f in report_out.get("findings", []):
        card_id = f.get("card_id")
        out = dict(f)
        out["frame"] = f"/sample/frames/cards/{card_id}.jpg"
        out["card"] = next((c for c in report_out.get("cards", [])
                            if c["card_id"] == card_id), None)
        (DATA / "findings" / f"{f['finding_id']}.json").write_text(json.dumps(out, indent=2))
    print("static data written:", len(report_out.get("findings", [])), "findings,",
          len(report_out.get("hero_frames", [])), "hero frames")


if __name__ == "__main__":
    main()
