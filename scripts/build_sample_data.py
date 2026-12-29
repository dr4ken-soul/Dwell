#!/usr/bin/env python3
"""Build the labelled sample report: run the real pipeline on the sample film,
store it, and export sample/report.json plus web-ready evidence frames.

Outputs:
  sample/report.json            bench data (cards, findings, summary)
  sample/frames/card-XXX.jpg    evidence frame per card (real frames)
  sample/frames/hero/f-XX.jpg   hero scrub frames (every 0.5s)
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agent.measure import analyse_film, extract_frames, FRAME_STEP_SECONDS  # noqa: E402
from agent.report import build_report_data  # noqa: E402
from PIL import Image  # noqa: E402


def main() -> None:
    sample_dir = ROOT / "sample"
    film = sample_dir / "dwell-sample-film.mp4"
    frames_dir = sample_dir / "frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    cards_dir = frames_dir / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)

    result = analyse_film(film, keep_dir=cards_dir)
    data = build_report_data("sample", result, sample=True)
    data["share_id"] = "sample"
    data["state"] = "verdict ready"

    # hero frames: one every 0.5s, scaled to 960 wide, jpg q78
    hero_dir = frames_dir / "hero"
    hero_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        frames = extract_frames(film, Path(td), every_seconds=0.5)
        hero_meta = []
        for i, (ts, png) in enumerate(frames):
            im = Image.open(png).convert("RGB")
            im.thumbnail((960, 540))
            out = hero_dir / f"h-{i:02d}.jpg"
            im.save(out, quality=78)
            hero_meta.append({"i": i, "t": round(ts, 2), "src": f"/sample/frames/hero/{out.name}"})

    data["hero_frames"] = hero_meta
    (sample_dir / "report.json").write_text(json.dumps(data, indent=2))
    print("cards:", len(data["cards"]), "findings:", len(data["findings"]),
          "counts:", data["summary"]["counts"], "hero:", len(hero_meta))


if __name__ == "__main__":
    main()
