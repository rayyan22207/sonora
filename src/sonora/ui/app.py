"""Sonora desktop buddy application shell."""

from __future__ import annotations

import flet as ft

from sonora.services.player import DemoPlayer
from sonora.ui.buddy import build_buddy
from sonora.ui.player import build_player
from sonora.ui import theme


def main(page: ft.Page) -> None:
    player = DemoPlayer()

    page.title = "Sonora"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = theme.BACKGROUND
    page.padding = 24
    page.window.width = 760
    page.window.height = 540
    page.window.min_width = 620
    page.window.min_height = 460

    def render() -> None:
        state = player.state

        def previous_track(_):
            player.previous_track()
            render()

        def toggle_playback(_):
            player.toggle_playback()
            render()

        def next_track(_):
            player.next_track()
            render()

        def seek(event):
            player.seek(event.control.value)
            render()

        def change_volume(event):
            player.set_volume(event.control.value)

        player_card = build_player(
            state=state,
            on_previous=previous_track,
            on_toggle=toggle_playback,
            on_next=next_track,
            on_seek=seek,
            on_volume=change_volume,
        )
        buddy_card = build_buddy(is_playing=state.is_playing)

        page.controls.clear()
        page.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        "SONORA",
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color=theme.TEXT,
                                    ),
                                    ft.Text(
                                        "A little world on your desktop.",
                                        size=11,
                                        color=theme.MUTED,
                                    ),
                                ],
                                spacing=2,
                            ),
                            ft.Container(expand=True),
                            ft.Text("DEMO MODE", size=9, color=theme.ACCENT),
                        ],
                    ),
                    ft.Row(
                        controls=[
                            ft.Container(content=player_card, expand=7),
                            ft.Container(content=buddy_card, expand=4),
                        ],
                        spacing=16,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                    ),
                    ft.Text(
                        "LOCAL PREVIEW  •  NO MUSIC PROVIDER CONNECTED",
                        size=9,
                        color=theme.MUTED,
                    ),
                ],
                spacing=18,
                expand=True,
            )
        )
        page.update()

    render()


if __name__ == "__main__":
    ft.run(main)
