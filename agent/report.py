"""Report writer: bench data plus the report and summary written back to Box.

Idempotent per check: the same check always writes the same report content,
keyed by check id, so a retry never creates a divergent copy. The report is
generated from measured values only; it never contains invented numbers.

Box write-back is the only external write Dwell makes (approved, Gate 4).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Optional

from .box import BoxConnector, BoxError
from .measure import CheckResult
from .store import Store
from .verdict import findings_for_card, sort_findings, verdict_summary


def build_report_data(check_id: str, result: CheckResult, sample: bool = False) -> dict:
    """Assemble the bench report payload from measured cards and findings."""
    cards_by_id = {c.card_id: c for c in result.cards}
    findings: list[dict] = []
    for card in result.cards:
        findings.extend(findings_for_card(card))
    findings = sort_findings(findings, cards_by_id)
    summary = verdict_summary(findings)
    return {
        "check_id": check_id,
        "sample": sample,
        "film": {
            "name": result.film_name,
            "duration_seconds": result.duration_seconds,
            "width": result.width,
            "height": result.height,
            "fps": result.fps,
        },
        "summary": summary,
        "cards": [
            {
                "card_id": c.card_id,
                "text": c.text,
                "word_count": c.word_count,
                "first_seen_seconds": c.first_seen_seconds,
                "last_seen_seconds": c.last_seen_seconds,
                "dwell_seconds": c.dwell_seconds,
                "required_seconds": c.required_seconds,
                "bounding_box": c.bounding_box,
                "ocr_confidence": c.ocr_confidence,
                "crop_survival": c.crop_survival,
                "contrast_min": c.contrast_min,
            }
            for c in result.cards
        ],
        "findings": findings,
    }


def persist_result(store: Store, check_id: str, result: CheckResult, sample: bool = False,
                   evidence_dir: Optional[Path] = None) -> dict:
    """Write cards, findings, frame evidence, history entry and report JSON."""
    data = build_report_data(check_id, result, sample)
    # cards
    for c in result.cards:
        store.add_card_to_check(
            check_id, c.card_id, c.text, c.word_count, c.first_seen_seconds,
            c.last_seen_seconds, c.dwell_seconds, c.required_seconds,
            json.dumps(c.bounding_box), c.ocr_confidence,
        )
    # findings + evidence
    cards_by_id = {c.card_id: c for c in result.cards}
    for f in data["findings"]:
        store.add_finding({
            "finding_id": f["finding_id"], "card_id": f["card_id"], "kind": f["kind"],
            "verdict": f["verdict"], "measured_value": f["measured_value"],
            "required_value": f["required_value"], "fix_text": f["fix_text"],
            "crop_survival": json.dumps(f["crop_survival"]),
        })
        card = cards_by_id.get(f["card_id"])
        if card is not None and evidence_dir is not None:
            img = evidence_dir / f"{card.card_id}.jpg"
            if img.exists():
                store.add_frame_evidence(f["finding_id"], card.evidence_seconds, str(img))
    # history entry
    from .store import HistoryEntry

    store.add_history_entry(HistoryEntry(
        check_id=check_id,
        film_name=result.film_name,
        finished_at="",  # filled by caller after finish_check
        verdict_counts=json.dumps(data["summary"]["counts"]),
        sample=sample,
    ))
    return data


def report_markdown(data: dict, share_url: str = "") -> str:
    """Human-readable report written back beside the film in Box."""
    s = data["summary"]["counts"]
    lines = [
        f"# Dwell report: {data['film']['name']}",
        "",
        f"{'SAMPLE FILM. ' if data['sample'] else ''}"
        f"Verdicts: {s['fail']} fail, {s['caution']} caution, {s['uncertain']} uncertain, {s['pass']} pass.",
        "",
        "Failing cards first, worst at top. Measured from the pixels; no model produced these numbers.",
        "",
    ]
    for f in data["findings"]:
        lines.append(f"- **{f['verdict'].upper()}** {f['finding_id']} ({f['kind']}): "
                     f"measured {f['measured_value']}, required {f['required_value']}. {f['fix_text']}")
    if share_url:
        lines += ["", f"Read the bench report: {share_url}"]
    return "\n".join(lines) + "\n"


def summary_markdown(data: dict, share_url: str = "") -> str:
    s = data["summary"]["counts"]
    lines = [
        f"Dwell check: {data['film']['name']}",
        f"{s['fail']} fail, {s['caution']} caution, {s['uncertain']} uncertain, {s['pass']} pass.",
    ]
    if share_url:
        lines.append(f"Bench report: {share_url}")
    if data["sample"]:
        lines.append("SAMPLE FILM with faults planted on purpose.")
    return "\n".join(lines) + "\n"


def write_back(store: Store, check_id: str, data: dict, share_url: str,
               connector: Optional[BoxConnector] = None) -> dict:
    """Upload the report and summary beside the film in Box. Idempotent."""
    connector = connector or BoxConnector()
    if not connector.available():
        return {"ok": False, "state": "connector_unavailable",
                "message": "Box is not connected, so the report stays on this server. "
                           "Finish setup to write it back."}
    folder = os.getenv("BOX_WATCHED_FOLDER_ID", connector.watched_folder)
    try:
        r = connector.upload(folder, f"dwell-report-{check_id}.md",
                             report_markdown(data, share_url).encode(), "Dwell bench report")
        sm = connector.upload(folder, f"dwell-summary-{check_id}.md",
                              summary_markdown(data, share_url).encode(), "Dwell summary")
    except BoxError as exc:
        return {"ok": False, "state": "writeback_failed", "message": exc.message}
    return {"ok": True, "state": "written", "report_file_id": r.get("id"),
            "summary_file_id": sm.get("id")}
