"""Spotify Authorization Code with PKCE for the Sonora desktop app."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import secrets
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlencode, urlparse, parse_qs

import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "").strip()
REDIRECT_URI = os.getenv(
    "SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback"
).strip()
SCOPES = "user-read-currently-playing user-read-playback-state user-modify-playback-state"

TOKEN_PATH = Path.home() / ".sonora" / "spotify_tokens.json"
AUTHORIZE_URL = "https://accounts.spotify.com/authorize"
TOKEN_URL = "https://accounts.spotify.com/api/token"


class SpotifyAuthError(RuntimeError):
    pass


class SpotifyAuth:
    def __init__(self) -> None:
        self._tokens: dict | None = self._load_tokens()

    @property
    def connected(self) -> bool:
        return bool(self._tokens and self._tokens.get("refresh_token"))

    def _load_tokens(self) -> dict | None:
        try:
            return json.loads(TOKEN_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None

    def _save_tokens(self, tokens: dict) -> None:
        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_PATH.write_text(json.dumps(tokens), encoding="utf-8")
        try:
            TOKEN_PATH.chmod(0o600)
        except OSError:
            pass
        self._tokens = tokens

    @staticmethod
    def _challenge(verifier: str) -> str:
        digest = hashlib.sha256(verifier.encode("ascii")).digest()
        return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")

    def connect(self, timeout: int = 180) -> None:
        if not CLIENT_ID:
            raise SpotifyAuthError(
                "SPOTIFY_CLIENT_ID is missing. Add it to the project .env file."
            )

        parsed = urlparse(REDIRECT_URI)
        if parsed.hostname not in {"127.0.0.1", "::1"} or not parsed.port:
            raise SpotifyAuthError(
                "Use a loopback redirect URI such as http://127.0.0.1:8888/callback."
            )

        verifier = secrets.token_urlsafe(64)
        state = secrets.token_urlsafe(24)
        result: dict[str, str] = {}
        completed = threading.Event()

        class CallbackHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                query = parse_qs(urlparse(self.path).query)
                result["state"] = query.get("state", [""])[0]
                result["code"] = query.get("code", [""])[0]
                result["error"] = query.get("error", [""])[0]
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(
                    b"<html><body><h2>Sonora connected.</h2>"
                    b"<p>You can close this tab and return to Sonora.</p></body></html>"
                )
                completed.set()

            def log_message(self, *_args):
                return

        server = HTTPServer((parsed.hostname, parsed.port), CallbackHandler)
        server.timeout = timeout

        params = {
            "client_id": CLIENT_ID,
            "response_type": "code",
            "redirect_uri": REDIRECT_URI,
            "scope": SCOPES,
            "state": state,
            "code_challenge_method": "S256",
            "code_challenge": self._challenge(verifier),
        }

        try:
            webbrowser.open(f"{AUTHORIZE_URL}?{urlencode(params)}")
            server.handle_request()
        finally:
            server.server_close()

        if not completed.is_set():
            raise SpotifyAuthError("Spotify sign-in timed out.")
        if result.get("state") != state:
            raise SpotifyAuthError("Spotify sign-in state validation failed.")
        if result.get("error"):
            raise SpotifyAuthError(f"Spotify authorization failed: {result['error']}")
        if not result.get("code"):
            raise SpotifyAuthError("Spotify did not return an authorization code.")

        response = requests.post(
            TOKEN_URL,
            data={
                "client_id": CLIENT_ID,
                "grant_type": "authorization_code",
                "code": result["code"],
                "redirect_uri": REDIRECT_URI,
                "code_verifier": verifier,
            },
            timeout=20,
        )
        response.raise_for_status()
        tokens = response.json()
        tokens["expires_at"] = int(time.time()) + int(tokens.get("expires_in", 3600))
        self._save_tokens(tokens)

    def access_token(self) -> str:
        if not self._tokens:
            raise SpotifyAuthError("Connect your Spotify account first.")

        if int(self._tokens.get("expires_at", 0)) <= int(time.time()) + 60:
            refresh_token = self._tokens.get("refresh_token")
            if not refresh_token:
                raise SpotifyAuthError("Spotify session expired. Reconnect your account.")

            response = requests.post(
                TOKEN_URL,
                data={
                    "client_id": CLIENT_ID,
                    "grant_type": "refresh_token",
                    "refresh_token": refresh_token,
                },
                timeout=20,
            )
            response.raise_for_status()
            refreshed = response.json()
            refreshed["refresh_token"] = refreshed.get("refresh_token", refresh_token)
            refreshed["expires_at"] = int(time.time()) + int(
                refreshed.get("expires_in", 3600)
            )
            self._save_tokens(refreshed)

        return self._tokens["access_token"]
