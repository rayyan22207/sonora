"""Spotify Web API client with explicit playback-device support."""

from __future__ import annotations

import requests

from sonora.core.spotify_auth import SpotifyAuth

API_ROOT = "https://api.spotify.com/v1"


class SpotifyAPIError(RuntimeError):
    def __init__(self, status_code: int, message: str):
        super().__init__(message)
        self.status_code = status_code


class SpotifyService:
    def __init__(self, auth: SpotifyAuth | None = None) -> None:
        self.auth = auth or SpotifyAuth()

    def _request(self, method: str, endpoint: str, **kwargs):
        headers = dict(kwargs.pop("headers", {}))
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
            raise SpotifyAPIError(response.status_code, detail)
        return response.json() if response.content else None

    def current_playback(self) -> dict | None:
        return self._request("GET", "/me/player")

    def devices(self) -> list[dict]:
        data = self._request("GET", "/me/player/devices") or {}
        return data.get("devices", [])

    def transfer_playback(self, device_id: str, play: bool = False) -> None:
        self._request(
            "PUT", "/me/player",
            json={"device_ids": [device_id], "play": play},
        )

    def play(self, device_id: str | None = None) -> None:
        params = {"device_id": device_id} if device_id else {}
        self._request("PUT", "/me/player/play", params=params)

    def pause(self, device_id: str | None = None) -> None:
        params = {"device_id": device_id} if device_id else {}
        self._request("PUT", "/me/player/pause", params=params)

    def play_pause(self, is_playing: bool, device_id: str | None = None) -> None:
        self.pause(device_id) if is_playing else self.play(device_id)

    def next_track(self, device_id: str | None = None) -> None:
        params = {"device_id": device_id} if device_id else {}
        self._request("POST", "/me/player/next", params=params)

    def previous_track(self, device_id: str | None = None) -> None:
        params = {"device_id": device_id} if device_id else {}
        self._request("POST", "/me/player/previous", params=params)

    def seek(self, position_ms: int, device_id: str | None = None) -> None:
        params = {"position_ms": max(0, position_ms)}
        if device_id:
            params["device_id"] = device_id
        self._request("PUT", "/me/player/seek", params=params)

    def set_volume(self, volume: int, device_id: str | None = None) -> None:
        params = {"volume_percent": max(0, min(100, volume))}
        if device_id:
            params["device_id"] = device_id
        self._request("PUT", "/me/player/volume", params=params)
