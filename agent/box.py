"""Box connector client.

Watches the intake folder, downloads a film, uploads report and summary.
Credentials come from the environment; the credential is never stored on the
Sprite filesystem, in the repo or in chat. Uses only the Python standard
library (Approved stack, Gate 8).

When credentials are absent the connector is *unavailable*: every call returns
a named failure state the app renders, never a silent skip. Box is used for
film intake and write-back only; Dwell never edits, moves or deletes anything
in Box (approved, Gate 4).
"""

from __future__ import annotations

import base64
import json
import os
from pathlib import Path
from typing import Optional
from urllib import request
from urllib.error import HTTPError
from urllib.parse import urlencode

BOX_API = "https://api.box.com/2.0"
BOX_UPLOAD = "https://upload.box.com/api/2.0"


class BoxError(Exception):
    """Named connector failure, with a message safe to render to Paul."""

    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind
        self.message = message


class BoxConnector:
    def __init__(self) -> None:
        self.client_id = os.getenv("BOX_CLIENT_ID", "")
        self.client_secret = os.getenv("BOX_CLIENT_SECRET", "")
        self.refresh_token = os.getenv("BOX_REFRESH_TOKEN", "")
        self.watched_folder = os.getenv("BOX_WATCHED_FOLDER_ID", "0")
        self._access_token: Optional[str] = None

    def available(self) -> bool:
        return bool(self.client_id and self.client_secret and self.refresh_token)

    def _auth(self) -> str:
        if not self.available():
            raise BoxError("auth", "Box is not connected. Finish setup, then retry.")
        if self._access_token:
            return self._access_token
        body = urlencode({
            "grant_type": "refresh_token",
            "refresh_token": self.refresh_token,
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }).encode()
        req = request.Request(
            f"{BOX_API}/oauth2/token",
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read())
        except Exception as exc:
            raise BoxError("auth", "Could not reach Box to reconnect.") from exc
        self._access_token = data.get("access_token")
        if not self._access_token:
            raise BoxError("auth", "Box access was revoked. Reconnect in setup.")
        self.refresh_token = data.get("refresh_token", self.refresh_token)
        return self._access_token

    def _headers(self, content: bool = False) -> dict:
        h = {
            "Authorization": f"Bearer {self._auth()}",
            "Accept": "application/json",
        }
        if content:
            h["Content-Type"] = "application/json"
        return h

    def list_folder(self, folder_id: Optional[str] = None) -> list[dict]:
        """List entries in the watched folder."""
        fid = folder_id or self.watched_folder
        url = f"{BOX_API}/folders/{fid}/items?limit=1000"
        try:
            with request.urlopen(
                request.Request(url, headers=self._headers()), timeout=30
            ) as resp:
                data = json.loads(resp.read())
        except HTTPError as exc:
            raise BoxError("folder", f"Box folder could not be read ({exc.code}).") from exc
        except Exception as exc:
            raise BoxError("folder", "Box folder could not be reached.") from exc
        return data.get("entries", [])

    def find_films(self, folder_id: Optional[str] = None) -> list[dict]:
        """Return film file entries that Dwell can analyse."""
        from .measure import SUPPORTED_EXTENSIONS

        films = []
        for entry in self.list_folder(folder_id):
            name = entry.get("name", "")
            ext = Path(name).suffix.lower()
            if entry.get("type") == "file" and ext in SUPPORTED_EXTENSIONS:
                films.append(entry)
        return films

    def download(self, file_id: str, dest: Path) -> Path:
        """Download a film by id. Real bytes only, never a generated stand-in."""
        try:
            with request.urlopen(
                request.Request(
                    f"{BOX_API}/files/{file_id}/content",
                    headers=self._headers(),
                ),
                timeout=60,
            ) as resp:
                dest.write_bytes(resp.read())
        except HTTPError as exc:
            raise BoxError("download", f"Could not download the film from Box ({exc.code}).") from exc
        except Exception as exc:
            raise BoxError("download", "Could not download the film from Box.") from exc
        return dest

    def upload(self, folder_id: str, filename: str, data: bytes, description: str = "") -> dict:
        """Upload a file (report or summary) into the folder."""
        boundary = "----DwellBoundary"
        body = bytearray()
        fields = []
        if description:
            fields.append(("description", description))
        fields.append(("parent_id", folder_id))
        for key, value in fields:
            body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"\r\n\r\n{value}\r\n".encode()
        body += (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
            f"filename=\"{filename}\"\r\nContent-Type: text/plain\r\n\r\n"
        ).encode()
        body += data
        body += f"\r\n--{boundary}--\r\n".encode()
        req = request.Request(
            f"{BOX_UPLOAD}/files/content",
            data=bytes(body),
            headers={
                "Authorization": f"Bearer {self._auth()}",
                "Content-Type": f"multipart/form-data; boundary={boundary}",
            },
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=60) as resp:
                payload = json.loads(resp.read())
        except HTTPError as exc:
            raise BoxError("upload", f"Could not write the report back to Box ({exc.code}).") from exc
        except Exception as exc:
            raise BoxError("upload", "Could not write the report back to Box.") from exc
        return payload
