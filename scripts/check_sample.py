#!/usr/bin/env python3
"""Run the measurement pipeline on the sample film and print verdicts.

Used for the sample-film acceptance check: Dwell must catch every planted
fault and the verdict values must match the planted timings.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agent.measure import analyse_film  # noqa: E402
from agent.verdict import findings_for_card, sort_findings  # noqa: E402


def main() -> None:
    film = ROOT / "sample" / "dwell-sample-film.mp4"
    res = analyse_film(film)
    print("UNREADABLE", res.unreadable, res.error or "")
    print("duration", res.duration_seconds, "size", res.width, res.height, "fps", res.fps)
    for c in res.cards:
        print(c.card_id, "|", repr(c.text), "| wc", c.word_count, "| dwell",
              c.dwell_seconds, "req", c.required_seconds, "conf", c.ocr_confidence,
              "| crop", c.crop_survival, "| contrast", c.contrast_min, "|", c.verdict)
    cards_by_id = {c.card_id: c for c in res.cards}
    allf = []
    for c in res.cards:
        allf.extend(findings_for_card(c))
    for f in sort_findings(allf, cards_by_id):
        print("FINDING", f["finding_id"], f["kind"], f["verdict"],
              f["measured_value"], "req", f["required_value"])
    print("JSON", json.dumps([c.__dict__ for c in res.cards], default=str)[:200])


if __name__ == "__main__":
    main()
