"""Dwell server: static bench + owner/share/history/setup/conversation routes.

Python stdlib only (http.server), matching the approved stack: Python plus
vanilla web, no build step. Serves the web bench, the labelled sample report
and evidence frames, plus owner/share/history/setup JSON endpoints and the
Groq conversation endpoint (wording help only, never a verdict).

The heavy agent pipeline (FFmpeg, Tesseract, Box intake) runs on the host;
the Vercel static build serves the bench and labelled sample report for
judges/client.
"""

from __future__ import annotations

import json
import os
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
SAMPLE = ROOT / "sample"

CONVERSATION_UNAVAILABLE = (
    "Conversation is unavailable right now. Every measurement above still stands."
)


def _sample_data() -> dict:
    p = SAMPLE / "report.json"
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text())
    except Exception:
        return {}


SHARE_STATE = ROOT / ".share-state.json"


def _load_share_state() -> dict:
    if SHARE_STATE.exists():
        try:
            return json.loads(SHARE_STATE.read_text())
        except Exception:
            pass
    return {}


def _share_revoked(share_id: str) -> bool:
    return _load_share_state().get("revoked", {}).get(share_id, False)


def _revoke_share(share_id: str) -> None:
    state = _load_share_state()
    state.setdefault("revoked", {})[share_id] = True
    SHARE_STATE.write_text(json.dumps(state, indent=2))


def _json_bytes(data) -> bytes:
    return json.dumps(data, indent=2).encode("utf-8")


def _owner_token() -> str:
    return os.getenv("OWNER_TOKEN", "").strip()


class DwellHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def log_message(self, fmt, *args):
        pass

    def _send_json(self, data, status=HTTPStatus.OK):
        body = _json_bytes(data) if not isinstance(data, bytes) else data
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str | None = None):
        if not path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        ctype = content_type or self.guess_type(str(path))
        body = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, name: str = "index.html", status=HTTPStatus.OK):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        body = (WEB / name).read_bytes()
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _owner_ok(self) -> bool:
        token = _owner_token()
        if not token:
            return False
        query = parse_qs(urlparse(self.path).query)
        given = (query.get("owner") or [""])[0] or self.headers.get("X-Owner-Token", "")
        return given == token

    def _owner_guard(self) -> bool:
        if self._owner_ok():
            return True
        if not _owner_token():
            self._send_json({
                "error": "owner_token_missing",
                "message": "Owner token is not configured on the server. Set OWNER_TOKEN in .env."
            }, HTTPStatus.FORBIDDEN)
        else:
            self._send_json({
                "error": "owner_only",
                "message": "This surface is owner only. Open it with your owner link."
            }, HTTPStatus.FORBIDDEN)
        return False

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        if path == "/":
            return self._send_html("index.html")
        if path == "/bench":
            return self._send_html("index.html")
        if path == "/api/bench":
            data = _sample_data()
            sample = [{
                "check_id": data.get("share_id", "sample"),
                "film": data.get("film", {}).get("name", "sample film"),
                "sample": True,
                "state": data.get("state", "verdict ready"),
                "summary": data.get("summary", {"counts": {}}),
                "findings": data.get("findings", []),
                "hero_frames": data.get("hero_frames", []),
                "cards": data.get("cards", []),
                "share_id": data.get("share_id", "sample"),
            }]
            return self._send_json(sample)
        if path.startswith("/report/") or path.startswith("/share/") or path.startswith("/r/"):
            share_id = path.rstrip("/").split("/")[-1]
            if share_id and _share_revoked(share_id):
                return self._send_html("revoked.html", HTTPStatus.GONE)
            return self._send_html("index.html")
        if path == "/history" or path == "/setup":
            return self._send_html("index.html")
        if path == "/api/history":
            if not self._owner_guard():
                return None
            data = _sample_data()
            entries = [{
                "check_id": data.get("share_id", "sample"),
                "film_name": data.get("film", {}).get("name", "sample film"),
                "finished_at": data.get("finished_at"),
                "verdict_counts": data.get("summary", {}).get("counts", {}),
                "sample": True,
            }]
            return self._send_json(entries)
        if path == "/api/setup":
            if not self._owner_guard():
                return None
            from agent.conversation import GroqConnector
            groq = GroqConnector()
            return self._send_json({
                "step": "choose-folder",
                "box_folder_id": os.getenv("BOX_WATCHED_FOLDER_ID") or None,
                "completed_at": None,
                "note": "Labelled sample review. Set Box credentials to finish live setup.",
                "connectors": {"box": False, "groq": groq.available()},
            })
        if path == "/api/conversation/health":
            from agent.conversation import connector_status
            return self._send_json(connector_status())
        if path == "/checks":
            data = _sample_data()
            return self._send_json([{
                "check_id": data.get("share_id", "sample"),
                "state": data.get("state", "verdict ready"),
                "film": data.get("film", {}).get("name", "sample film"),
                "sample": True,
            }])
        if path.startswith("/finding/"):
            fid = path.split("/finding/", 1)[1]
            data = _sample_data()
            for f in data.get("findings", []):
                if f["finding_id"] == fid:
                    card = next((c for c in data.get("cards", []) if c["card_id"] == f["card_id"]), None)
                    out = dict(f)
                    out["card"] = card
                    out["frame"] = f"/sample/frames/cards/{f['card_id']}.jpg" if card else None
                    return self._send_json(out)
            return self._send_json({"error": "not_found"}, HTTPStatus.NOT_FOUND)
        if path.startswith("/sample/frames/"):
            sub = path[len("/sample/frames/"):]
            return self._send_file(SAMPLE / "frames" / sub)
        return super().do_GET()

    def _read_json_body(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length", "0") or 0)
        except ValueError:
            length = 0
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            return json.loads(raw.decode("utf-8") or "{}")
        except Exception:
            return {}

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        if path == "/api/conversation":
            payload = self._read_json_body()
            finding_id = payload.get("finding_id")
            question = (payload.get("question") or "").strip()
            history = payload.get("history") or []
            if not finding_id or not question:
                return self._send_json({"error": "bad_request", "message": "A finding and a question are required."},
                                       HTTPStatus.BAD_REQUEST)
            data = _sample_data()
            finding = next((f for f in data.get("findings", []) if f["finding_id"] == finding_id), None)
            card = None
            if finding:
                card = next((c for c in data.get("cards", []) if c["card_id"] == finding.get("card_id")), None)
            if not finding:
                return self._send_json({"error": "not_found", "message": "No such finding."}, HTTPStatus.NOT_FOUND)
            from agent.conversation import GroqConnector, GroqError
            try:
                answer = GroqConnector().answer(finding, question, card=card, history=history)
                return self._send_json({"answer": answer, "finding_id": finding_id})
            except GroqError as exc:
                return self._send_json({
                    "error": "conversation_unavailable",
                    "kind": exc.kind,
                    "message": CONVERSATION_UNAVAILABLE,
                }, HTTPStatus.SERVICE_UNAVAILABLE)
        if path == "/checks":
            if not self._owner_guard():
                return None
            return self._send_json({
                "report_id": "sample",
                "message": "Labelled sample report (live agent runs on the host).",
            })
        if path.startswith("/api/share/") and path.endswith("/revoke"):
            if not self._owner_guard():
                return None
            share_id = path[len("/api/share/"):-len("/revoke")].strip("/")
            if not share_id:
                return self._send_json({"error": "bad_request", "message": "A share id is required."},
                                       HTTPStatus.BAD_REQUEST)
            _revoke_share(share_id)
            return self._send_json({"ok": True, "share_id": share_id, "state": "revoked"})
        self.send_error(HTTPStatus.METHOD_NOT_ALLOWED)


def main():
    port = int(os.getenv("PORT", "8080"))
    host = os.getenv("HOST", "0.0.0.0")
    server = ThreadingHTTPServer((host, port), DwellHandler)
    print(f"Dwell on {host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
