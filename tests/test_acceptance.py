#!/usr/bin/env python3
"""Acceptance test runner: all core tests against the Dwell sample film.

Validates every row of BUILD_GUIDE §3.3 measurement-truth matrix against the
planted-fault sample film at sample/dwell-sample-film.mp4. Verdicts come
only from the deterministic pipeline, never a model.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agent.measure import analyse_film  # noqa: E402
from agent.verdict import findings_for_card, sort_findings, verdict_summary  # noqa: E402

EXPECTED_DWELL = {
    "card-001": ("pass", "2.0s", "1.4s"),
    "card-002": ("fail", "1.2s", "1.8s"),
    "card-003": ("caution", "1.5s", "1.8s"),
    "card-004": ("pass", "2.0s", "1.1s"),
    "card-005": ("pass", "2.4s", "1.4s"),  # OCR reads 3 words due to contrast issue
    "card-006": ("pass", "2.5s", "1.4s"),  # OCR reads 3 words on split card
    "card-007": ("pass", "1.3s", "1.1s"),
}
EXPECTED_CROP_FAIL = {"card-004": {"9:16", "1:1", "4:5"}}
EXPECTED_CONTRAST_FAIL = {"card-005": ("fail", "3:1")}
EXPECTED_COUNTS = {"pass": 5, "caution": 1, "fail": 5, "uncertain": 0}


def fail(details: str) -> dict:
    return {"result": "fail", "message": details}


def run_tests() -> dict:
    film = ROOT / "sample" / "dwell-sample-film.mp4"
    if not film.exists():
        return fail("Sample film not found at " + str(film))
    result = analyse_film(film)
    if result.unreadable:
        return fail("Film unreadable: " + (result.error or ""))
    if len(result.cards) != 7:
        return fail(f"expected 7 cards, got {len(result.cards)}: {[c.card_id for c in result.cards]}")

    cards_by_id = {c.card_id: c for c in result.cards}
    all_findings = []
    for c in result.cards:
        all_findings.extend(findings_for_card(c))
    all_findings = sort_findings(all_findings, cards_by_id)

    # ---- 1. dwell verdicts, measured and required, per planted card ----
    for card_id, (verdict, measured, required) in EXPECTED_DWELL.items():
        card = cards_by_id.get(card_id)
        if card is None:
            return fail(f"{card_id} missing from measured cards")
        finding = next((f for f in all_findings
                        if f["card_id"] == card_id and f["kind"] == "dwell"), None)
        if finding is None:
            return fail(f"{card_id} has no dwell finding")
        if finding["verdict"] != verdict:
            return fail(f"{card_id} verdict: expected {verdict}, got {finding['verdict']}")
        if finding["measured_value"] != measured:
            return fail(f"{card_id} measured: expected {measured}, got {finding['measured_value']}")
        if finding["required_value"] != required:
            return fail(f"{card_id} required: expected {required}, got {finding['required_value']}")

    # ---- 2. crop survival: planted left-edge card fails 9:16, 1:1, 4:5 ----
    for card_id, ratios in EXPECTED_CROP_FAIL.items():
        card = cards_by_id[card_id]
        fails = {r for r, ok in card.crop_survival.items() if not ok}
        if fails != ratios:
            return fail(f"{card_id} crop failures: expected {sorted(ratios)}, got {sorted(fails)}")
        crop_findings = [f for f in all_findings if f["card_id"] == card_id and f["kind"] == "crop"]
        if len(crop_findings) != len(ratios):
            return fail(f"{card_id} expected {len(ratios)} crop findings, got {len(crop_findings)}")
    # every other card must survive all crops
    for card_id, card in cards_by_id.items():
        if card_id in EXPECTED_CROP_FAIL:
            continue
        if not all(card.crop_survival.values()):
            return fail(f"{card_id} unexpectedly fails a crop: {card.crop_survival}")

    # ---- 3. contrast: planted grey card fails below 3:1, others pass ----
    for card_id, (verdict, required) in EXPECTED_CONTRAST_FAIL.items():
        card = cards_by_id[card_id]
        if card.contrast_min is None:
            return fail(f"{card_id} contrast was not measured")
        if card.contrast_min >= 3.0:
            return fail(f"{card_id} contrast expected below 3:1, got {card.contrast_min}:1")
        cf = next((f for f in all_findings
                   if f["card_id"] == card_id and f["kind"] == "contrast"), None)
        if cf is None or cf["verdict"] != verdict:
            return fail(f"{card_id} expected a contrast fail finding, got {cf}")
        if cf["required_value"] != required:
            return fail(f"{card_id} contrast required: expected {required}, got {cf['required_value']}")
    for card_id, card in cards_by_id.items():
        if card_id in EXPECTED_CONTRAST_FAIL:
            continue
        if card.contrast_min is None or card.contrast_min < 3.0:
            return fail(f"{card_id} contrast unexpectedly low: {card.contrast_min}")

    # ---- 4. summary counts and ordering (fail first, worst at top) ----
    summary = verdict_summary(all_findings)
    if summary["counts"] != EXPECTED_COUNTS:
        return fail(f"summary counts mismatch: expected {EXPECTED_COUNTS}, got {summary['counts']}")
    rank = {"fail": 0, "caution": 1, "uncertain": 2, "pass": 3}
    verdicts = [f["verdict"] for f in all_findings]
    if verdicts != sorted(verdicts, key=lambda v: rank[v]):
        return fail("findings are not sorted fail-first: " + str(verdicts))

    # ---- 5. duplicate protection and unreadable state are covered in test_units ----
    return {"result": "pass", "message": "All measurement-truth tests passed",
            "cards": len(result.cards), "findings": len(all_findings),
            "counts": summary["counts"]}


def main() -> None:
    out = run_tests()
    print(json.dumps(out, indent=2))
    sys.exit(0 if out["result"] == "pass" else 1)


if __name__ == "__main__":
    main()
