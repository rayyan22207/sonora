"""Sonora desktop application."""

from __future__ import annotations

import asyncio

import flet as ft

from sonora import const
from sonora.core.spotify_auth import SpotifyAuth, SpotifyAuthError
from sonora.services.spotify import SpotifyService, SpotifyAPIError
from sonora.ui.player import build_player


def main(page: ft.Page) -> None:
    auth = SpotifyAuth()
    spotify = SpotifyService(auth)

    state = {
        "track": None,
        "is_playing": False,
        "progress_ms": 0,
        "duration_ms": 1,
        "status": "Connect your Spotify account to begin.",
        "busy": False,
    }

    page.title = "Sonora"
    page.padding = 0
    page.spacing = 0
    page.bgcolor = ft.Colors.TRANSPARENT
    page.window.width = const.WINDOW_WIDTH
    page.window.height = const.WINDOW_HEIGHT
    page.window.resizable = const.RESIZABLE
    page.window.frameless = const.FRAMELESS
    page.window.bgcolor = ft.Colors.TRANSPARENT
    page.window.always_on_top = const.ALWAYS_ON_TOP

    def render() -> None:
        page.controls.clear()
        page.add(
            build_player(
                track=state["track"],
                is_playing=state["is_playing"],
                progress_ms=state["progress_ms"],
                duration_ms=state["duration_ms"],
                connected=auth.connected,
                status_message=state["status"],
                on_connect=connect_spotify,
                on_refresh=refresh_playback,
                on_play_pause=toggle_playback,
                on_previous=previous_track,
                on_next=next_track,
                on_seek=seek,
                on_minimize=minimize_window,
                on_close=close_window,
            )
        )
        page.update()

    def minimize_window(_event) -> None:
        page.window.minimized = True
        page.update()

    def close_window(_event) -> None:
        page.window.close()

    async def connect_spotify(_event) -> None:
        if state["busy"]:
            return
        state["busy"] = True
        state["status"] = "Waiting for Spotify authorization..."
        render()
        try:
            await asyncio.to_thread(auth.connect)
            state["status"] = "Spotify connected."
            await load_playback()
        except Exception as exc:
            state["status"] = str(exc)[:110]
        finally:
            state["busy"] = False
            render()

    async def load_playback() -> None:
        playback = await asyncio.to_thread(spotify.current_playback)
        if not playback or not playback.get("item"):
            state.update(
                track=None,
                is_playing=False,
                progress_ms=0,
                duration_ms=1,
                status="Spotify connected. Start playback on a Spotify device.",
            )
            return

        item = playback["item"]
        state.update(
            track=item,
            is_playing=bool(playback.get("is_playing")),
            progress_ms=int(playback.get("progress_ms") or 0),
            duration_ms=int(item.get("duration_ms") or 1),
            status=f"DEVICE: {playback.get('device', {}).get('name', 'Spotify')}",
        )

    async def refresh_playback(_event=None) -> None:
        if not auth.connected or state["busy"]:
            return
        state["busy"] = True
        try:
            await load_playback()
        except (SpotifyAuthError, SpotifyAPIError, Exception) as exc:
            state["status"] = str(exc)[:110]
        finally:
            state["busy"] = False
            render()

    async def run_command(command) -> None:
        if not auth.connected or state["busy"]:
            return
        state["busy"] = True
        try:
            await asyncio.to_thread(command)
            await load_playback()
        except Exception as exc:
            state["status"] = str(exc)[:110]
        finally:
            state["busy"] = False
            render()

    async def toggle_playback(_event) -> None:
        await run_command(
            lambda: spotify.play_pause(state["is_playing"])
        )

    async def next_track(_event) -> None:
        await run_command(spotify.next_track)

    async def previous_track(_event) -> None:
        await run_command(spotify.previous_track)

    async def seek(event) -> None:
        await run_command(
            lambda: spotify.seek(int(event.control.value))
        )

    render()

    if auth.connected:
        page.run_task(refresh_playback)


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.FLET_APP)
