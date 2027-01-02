"""Groq conversation connector: wording help only, never a measurement.

Answers questions about a selected finding, citing the measured values given
to it. Never produces a measurement or a verdict: verdicts come only from the
deterministic pipeline (Gate 1). Uses only the Python standard library
(Approved stack, Gate 8).

When the key is absent the connector is *unavailable*: the bench keeps every
measurement visible and shows the approved unavailable copy with a retry,
never a silent skip or a made-up answer.
"""

from __future__ import annotations

import json
import os
from typing import Optional
from urllib import request
from urllib.error import HTTPError

GROQ_API = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODELS_API = "https://api.groq.com/openai/v1/models"
DEFAULT_MODEL = "openai/gpt-oss-120b"

UNAVAILABLE_COPY = (
    "Conversation is unavailable right now. Every measurement above still stands."
)

SYSTEM_PROMPT = (
    "You are Dwell's bench assistant. Dwell measures burned-in text in a "
    "motion film frame by frame: reading time (required dwell equals 0.4 "
    "seconds plus 0.35 seconds per word, pass at or above, caution within 20 "
    "percent below, fail beyond), crop survival (9:16, 1:1 and 4:5 against "
    "the 16:9 master, including platform interface zones), and contrast "
    "(minimum 3:1 against the pixels behind the text across the whole hold). "
    "Low OCR confidence means uncertain, never fail. You answer only about the "
    "selected finding's measured values and the fix. You never change a "
    "verdict and never invent a measurement or number. Use plain language, "
    "British English, no em dashes. Keep answers short, two or three "
    "sentences. Always name the measured values you are citing."
)


class GroqError(Exception):
    """Named connector failure with a message safe to render to the owner."""

    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind
        self.message = message


class GroqConnector:
    def __init__(self) -> None:
        self.api_key = os.getenv("GROQ_API_KEY", "")
        self.model = os.getenv("GROQ_MODEL", DEFAULT_MODEL)

    def available(self) -> bool:
        return bool(self.api_key)

    def list_models(self) -> list[str]:
        """List active Groq model ids. Used once to verify the configured model."""
        if not self.available():
            raise GroqError("auth", "Groq is not connected.")
        req = request.Request(
            GROQ_MODELS_API,
            headers={"Authorization": f"Bearer {self.api_key}",
                     "User-Agent": "Dwell/1.0 (bench assistant)"},
            method="GET",
        )
        try:
            with request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read())
        except Exception as exc:
            raise GroqError("models", "Could not reach Groq to list models.") from exc
        return [m.get("id", "") for m in payload.get("data", [])]

    @staticmethod
    def _finding_context(finding: dict, card: Optional[dict]) -> str:
        ctx = {
            "finding_id": finding.get("finding_id"),
            "kind": finding.get("kind"),
            "verdict": finding.get("verdict"),
            "measured_value": finding.get("measured_value"),
            "required_value": finding.get("required_value"),
            "fix_text": finding.get("fix_text"),
            "crop_survival": finding.get("crop_survival"),
        }
        if card:
            ctx["card"] = {
                "card_id": card.get("card_id"),
                "text": card.get("text"),
                "word_count": card.get("word_count"),
                "dwell_seconds": card.get("dwell_seconds"),
                "required_seconds": card.get("required_seconds"),
                "ocr_confidence": card.get("ocr_confidence"),
                "contrast_min": card.get("contrast_min"),
            }
        return json.dumps(ctx, ensure_ascii=False)

    def answer(self, finding: dict, question: str, card: Optional[dict] = None,
               history: Optional[list[dict]] = None) -> str:
        """Answer a question about the selected finding, citing its measured values."""
        if not self.available():
            raise GroqError("auth", UNAVAILABLE_COPY)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.append({
            "role": "system",
            "content": "Selected finding measured values: " + self._finding_context(finding, card),
        })
        for m in history or []:
            if m.get("role") in ("user", "assistant") and m.get("text"):
                messages.append({"role": m["role"], "content": m["text"]})
        messages.append({"role": "user", "content": question})
        body = json.dumps({
            "model": self.model,
            "messages": messages,
            "temperature": 0.2,
            "max_tokens": 300,
        }).encode()
        req = request.Request(
            GROQ_API,
            data=body,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "User-Agent": "Dwell/1.0 (bench assistant)",
            },
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=45) as resp:
                payload = json.loads(resp.read())
        except HTTPError as exc:
            raise GroqError("http", f"Groq answered with an error ({exc.code}).") from exc
        except Exception as exc:
            raise GroqError("network", "Could not reach Groq right now.") from exc
        choices = payload.get("choices") or []
        if not choices:
            raise GroqError("empty", "Groq returned no answer.")
        text = (choices[0].get("message") or {}).get("content", "").strip()
        if not text:
            raise GroqError("empty", "Groq returned an empty answer.")
        return text


def connector_status() -> dict:
    """Small status dict for setup and health surfaces."""
    c = GroqConnector()
    return {"available": c.available(), "model": c.model}
