"""Sonora desktop application with continuously synchronized Spotify playback."""

from __future__ import annotations

import asyncio

import flet as ft

from sonora import const
from sonora.core.spotify_auth import SpotifyAuth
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
        "devices": [],
        "device_id": None,
        "volume": 50,
        "status": "Connect Spotify to begin.",
        "busy": False,
        "last_track_id": None,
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
        page.add(build_player(
            track=state["track"],
            is_playing=state["is_playing"],
            progress_ms=state["progress_ms"],
            duration_ms=state["duration_ms"],
            connected=auth.connected,
            status_message=state["status"],
            devices=state["devices"],
            selected_device_id=state["device_id"],
            volume=state["volume"],
            on_connect=connect_spotify,
            on_refresh=refresh_playback,
            on_play_pause=toggle_playback,
            on_previous=previous_track,
            on_next=next_track,
            on_seek=seek,
            on_volume=change_volume,
            on_device_change=select_device,
            on_minimize=minimize_window,
            on_close=close_window,
        ))
        page.update()

    def minimize_window(_event):
        page.window.minimized = True
        page.update()

    def close_window(_event):
        page.window.close()

    async def sync_from_spotify() -> None:
        playback, devices = await asyncio.gather(
            asyncio.to_thread(spotify.current_playback),
            asyncio.to_thread(spotify.devices),
        )
        state["devices"] = devices
        active = playback.get("device") if playback else None
        if active:
            state["device_id"] = active.get("id")
            state["volume"] = active.get("volume_percent") or state["volume"]
        elif state["device_id"] and not any(
            d.get("id") == state["device_id"] for d in devices
        ):
            state["device_id"] = None

        if not playback or not playback.get("item"):
            state.update(
                track=None, is_playing=False, progress_ms=0, duration_ms=1,
                status="CONNECTED · Select a Spotify device and start playback.",
                last_track_id=None,
            )
            return

        item = playback["item"]
        state.update(
            track=item,
            is_playing=bool(playback.get("is_playing")),
            progress_ms=int(playback.get("progress_ms") or 0),
            duration_ms=max(1, int(item.get("duration_ms") or 1)),
            status=f"PLAYING ON · {active.get('name', 'SPOTIFY') if active else 'SPOTIFY'}",
            last_track_id=item.get("id"),
        )

    async def connect_spotify(_event):
        if state["busy"]:
            return
        state["busy"] = True
        state["status"] = "WAITING FOR SPOTIFY AUTHORIZATION..."
        render()
        try:
            await asyncio.to_thread(auth.connect)
            await sync_from_spotify()
        except Exception as exc:
            state["status"] = f"CONNECTION ERROR · {exc}"[:120]
        finally:
            state["busy"] = False
            render()

    async def refresh_playback(_event=None):
        if not auth.connected or state["busy"]:
            return
        state["busy"] = True
        try:
            await sync_from_spotify()
        except Exception as exc:
            state["status"] = f"SYNC ERROR · {exc}"[:120]
        finally:
            state["busy"] = False
            render()

    async def execute(command):
        if not auth.connected or state["busy"]:
            return
        state["busy"] = True
        try:
            await asyncio.to_thread(command)
            await sync_from_spotify()
        except SpotifyAPIError as exc:
            if exc.status_code == 404:
                state["status"] = "NO ACTIVE DEVICE · Open Spotify or select a device."
            elif exc.status_code == 403:
                state["status"] = "SPOTIFY DENIED THIS ACTION · Check Premium and device."
            else:
                state["status"] = f"SPOTIFY ERROR · {exc}"[:120]
        except Exception as exc:
            state["status"] = f"ERROR · {exc}"[:120]
        finally:
            state["busy"] = False
            render()

    async def toggle_playback(_event):
        await execute(lambda: spotify.play_pause(
            state["is_playing"], state["device_id"]
        ))

    async def next_track(_event):
        await execute(lambda: spotify.next_track(state["device_id"]))

    async def previous_track(_event):
        await execute(lambda: spotify.previous_track(state["device_id"]))

    async def seek(event):
        await execute(lambda: spotify.seek(
            int(event.control.value), state["device_id"]
        ))

    async def change_volume(event):
        await execute(lambda: spotify.set_volume(
            int(event.control.value), state["device_id"]
        ))

    async def select_device(event):
        state["device_id"] = event.control.value or None
        device = next(
            (d for d in state["devices"] if d.get("id") == state["device_id"]),
            None,
        )
        if device:
            await execute(lambda: spotify.transfer_playback(device["id"]))
        else:
            render()

    async def polling_loop():
        while True:
            await asyncio.sleep(3)
            if auth.connected and not state["busy"]:
                try:
                    await sync_from_spotify()
                    render()
                except Exception as exc:
                    state["status"] = f"SYNC ERROR · {exc}"[:120]
                    render()

    render()
    if auth.connected:
        page.run_task(polling_loop)


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.FLET_APP)
