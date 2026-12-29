"""Dwell server: static bench + owner/share/history/setup routes.

Python stdlib only (http.server), matching the approved stack: Python plus
vanilla web, no build step. Serves the web bench, the labelled sample report
and evidence frames, plus owner/share/history/setup JSON endpoints.

The heavy agent pipeline (FFmpeg, Tesseract, Box intake) runs on the host;
the Vercel static build serves the bench and labelled sample report for
judges/client.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
SAMPLE = ROOT / "sample"


def _sample_data() -> dict:
    p = SAMPLE / "report.json"
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text())
    except Exception:
        return {}


def _json_bytes(data) -> bytes:
    return json.dumps(data, indent=2).encode("utf-8")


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

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        query = parsed.query

        if path == "/":
            return self._send_html("index.html")
        if path == "/bench":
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
        if path.startswith("/report/"):
            rid = path.split("/report/", 1)[1]
            data = _sample_data()
            if rid == "sample" or rid == data.get("share_id"):
                return self._send_json(data)
            return self._send_json({"error": "not_found", "message": "Report not found."},
                                        HTTPStatus.NOT_FOUND)
        if path.startswith("/r/"):
            rid = path.split("/r/", 1)[1]
            data = _sample_data()
            if rid == "sample" or rid == data.get("share_id"):
                return self._send_html("index.html")
            return self._send_json({"error": "not_found", "message": "No such share link."},
                                        HTTPStatus.NOT_FOUND)
        if path == "/history":
            data = _sample_data()
            entries = [{
                "check_id": data.get("share_id", "sample"),
                "film_name": data.get("film", {}).get("name", "sample film"),
                "finished_at": data.get("finished_at"),
                "verdict_counts": data.get("summary", {}).get("counts", {}),
                "sample": True,
            }]
            return self._send_json(entries)
        if path == "/setup":
            data = _sample_data()
            return self._send_json({
                "step": "connect-box",
                "box_folder_id": None,
                "completed_at": None,
                "note": "Labelled sample review; the live agent runs on the host. Set box credentials to finish setup.",
            })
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
        # static asset
        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        if path == "/checks":
            return self._send_json({"report_id": "sample",
                                        "message": "Labelled sample report (live agent runs on the host)."})
        self.send_error(HTTPStatus.METHOD_NOT_ALLOWED)


def main():
    port = int(os.getenv("PORT", "8080"))
    host = os.getenv("HOST", "0.0.0.0")
    server = ThreadingHTTPServer((host, port), DwellHandler)
    print(f"Dwell on {host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
