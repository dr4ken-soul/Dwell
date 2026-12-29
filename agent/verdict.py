"""Verdict rules: pass, caution, fail, uncertain — from approved thresholds.

Applied to measured cards only. Never a model verdict.
"""

from __future__ import annotations

import json

from .measure import (
    CAUTION_BAND,
    CROP_RATIOS,
    CONTRAST_MIN_RATIO,
    OCR_CONFIDENCE_THRESHOLD,
    PER_WORD_SECONDS,
    Card,
)


def fmt_seconds(v: float) -> str:
    return f"{v:.1f}s"


def fmt_ts(seconds: float) -> str:
    m = int(seconds) // 60
    s = int(seconds) % 60
    return f"00:{m:02d}:{s:02d}" if m else f"00:{s:02d}"


def _word_cut_advice(shortfall_seconds: float) -> int:
    return max(0, int((shortfall_seconds / PER_WORD_SECONDS) + 0.999))


def dwell_finding(card: Card) -> dict:
    """Dwell/uncertain verdict for one card, with measured + required values."""
    if card.ocr_confidence < OCR_CONFIDENCE_THRESHOLD:
        return {
            "finding_id": f"{card.card_id}-uncertain",
            "card_id": card.card_id,
            "kind": "uncertain",
            "verdict": "uncertain",
            "measured_value": f"{card.ocr_confidence:.0f}% confidence",
            "required_value": "confident read",
            "fix_text": "Dwell could not read this card with confidence. The frame is shown so you can judge it yourself.",
            "crop_survival": card.crop_survival,
        }
    measured = fmt_seconds(card.dwell_seconds)
    required = fmt_seconds(card.required_seconds)
    if card.dwell_seconds >= card.required_seconds:
        return {
            "finding_id": f"{card.card_id}-dwell",
            "card_id": card.card_id,
            "kind": "dwell",
            "verdict": "pass",
            "measured_value": measured,
            "required_value": required,
            "fix_text": "No change needed.",
            "crop_survival": card.crop_survival,
        }
    shortfall = card.shortfall_seconds
    margin = shortfall / card.required_seconds
    hold = fmt_seconds(shortfall)
    if margin <= CAUTION_BAND:
        return {
            "finding_id": f"{card.card_id}-dwell",
            "card_id": card.card_id,
            "kind": "dwell",
            "verdict": "caution",
            "measured_value": measured,
            "required_value": required,
            "fix_text": f"Close. It shows for {measured} and needs {required}. Hold it {hold} longer.",
            "crop_survival": card.crop_survival,
        }
    cut = _word_cut_advice(shortfall)
    return {
        "finding_id": f"{card.card_id}-dwell",
        "card_id": card.card_id,
        "kind": "dwell",
        "verdict": "fail",
        "measured_value": measured,
        "required_value": required,
        "fix_text": (
            f"Hold it {hold} longer, or cut {cut} word{'s' if cut != 1 else ''}. "
            f"{card.word_count} word(s), required {required}."
        ),
        "crop_survival": card.crop_survival,
    }


def crop_findings(card: Card) -> list[dict]:
    """One finding per crop ratio the card's text fails to survive."""
    out: list[dict] = []
    for ratio, survives in card.crop_survival.items():
        if not survives:
            out.append({
                "finding_id": f"{card.card_id}-crop-{ratio.replace(':', 'x')}",
                "card_id": card.card_id,
                "kind": "crop",
                "verdict": "fail",
                "measured_value": f"cut off in {ratio}",
                "required_value": f"inside {ratio} safe area",
                "fix_text": (
                    f"Cut off in {ratio}. This line sits outside the safe area "
                    f"including platform interface zones. Move it inside or shorten it."
                ),
                "crop_survival": card.crop_survival,
            })
    return out


def contrast_findings(card: Card) -> list[dict]:
    """Contrast finding when measured minimum over the hold is below AA."""
    if card.contrast_min is None:
        return []
    if card.contrast_min >= CONTRAST_MIN_RATIO:
        return []
    return [{
        "finding_id": f"{card.card_id}-contrast",
        "card_id": card.card_id,
        "kind": "contrast",
        "verdict": "fail",
        "measured_value": f"{card.contrast_min:.1f}:1",
        "required_value": f"{CONTRAST_MIN_RATIO:.0f}:1",
        "fix_text": (
            f"Contrast measured {card.contrast_min:.1f}:1 against the pixels behind it, "
            f"across the whole hold. It needs at least {CONTRAST_MIN_RATIO:.0f}:1. "
            f"Brighten the text or darken what sits behind it."
        ),
        "crop_survival": card.crop_survival,
    }]


def findings_for_card(card: Card) -> list[dict]:
    """All findings for a card: dwell (or uncertain) first, then crop, contrast."""
    findings = [dwell_finding(card)]
    # Crop and contrast checks only apply to confidently-read cards.
    if card.ocr_confidence >= OCR_CONFIDENCE_THRESHOLD:
        findings.extend(crop_findings(card))
        findings.extend(contrast_findings(card))
    return findings


VERDICT_RANK = {"fail": 0, "caution": 1, "uncertain": 2, "pass": 3}


def verdict_summary(findings: list[dict]) -> dict:
    counts = {"pass": 0, "caution": 0, "fail": 0, "uncertain": 0}
    for f in findings:
        counts[f["verdict"]] += 1
    worst = "pass"
    for rank in ("fail", "uncertain", "caution", "pass"):
        if counts[rank]:
            worst = rank
            break
    return {"counts": counts, "worst": worst}


def sort_findings(findings: list[dict], cards_by_id: dict) -> list[dict]:
    """Failing first, worst at top; within a verdict, earliest timestamp first."""
    def key(f: dict):
        card = cards_by_id.get(f["card_id"])
        ts = card.evidence_seconds if card else 0.0
        kind_rank = {"dwell": 0, "crop": 1, "contrast": 2, "uncertain": 3}.get(f["kind"], 4)
        return (VERDICT_RANK.get(f["verdict"], 9), ts, kind_rank, f["finding_id"])
    return sorted(findings, key=key)


def json_crop(card: Card) -> str:
    return json.dumps(card.crop_survival, sort_keys=True)
