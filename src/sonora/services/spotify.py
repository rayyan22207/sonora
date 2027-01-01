"""Small Spotify Web API client used by the desktop player."""

from __future__ import annotations

import requests

from sonora.core.spotify_auth import SpotifyAuth

API_ROOT = "https://api.spotify.com/v1"


class SpotifyAPIError(RuntimeError):
    pass


class SpotifyService:
    def __init__(self, auth: SpotifyAuth | None = None) -> None:
        self.auth = auth or SpotifyAuth()

    def _request(self, method: str, endpoint: str, **kwargs):
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {self.auth.access_token()}"
        response = requests.request(
            method, f"{API_ROOT}{endpoint}", headers=headers, timeout=15, **kwargs
        )
        if response.status_code == 204:
            return None
        if not response.ok:
            try:
                detail = response.json().get("error", {}).get("message", response.text)
            except ValueError:
                detail = response.text
            raise SpotifyAPIError(f"Spotify API {response.status_code}: {detail}")
        return response.json() if response.content else None

    def current_playback(self) -> dict | None:
        return self._request("GET", "/me/player")

    def play_pause(self, is_playing: bool) -> None:
        self._request("PUT" if is_playing else "PUT", "/me/player/" + (
            "pause" if is_playing else "play"
        ))

    def next_track(self) -> None:
        self._request("POST", "/me/player/next")

    def previous_track(self) -> None:
        self._request("POST", "/me/player/previous")

    def seek(self, position_ms: int) -> None:
        self._request("PUT", "/me/player/seek", params={"position_ms": max(0, position_ms)})

    def set_volume(self, volume: int) -> None:
        self._request(
            "PUT", "/me/player/volume", params={"volume_percent": max(0, min(100, volume))}
        )
