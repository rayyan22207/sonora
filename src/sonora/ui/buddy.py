"""Desktop buddy presentation component."""

import flet as ft

from sonora.ui import theme


def build_buddy(is_playing: bool = False) -> ft.Control:
    mood = "Enjoying the music" if is_playing else "Waiting for a soundtrack"
    face = "( •ᴗ• )" if is_playing else "( ˘ᴗ˘ )"

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("YOUR BUDDY", size=10, weight=ft.FontWeight.BOLD, color=theme.MUTED),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text("🦝", size=48),
                            ft.Text(face, size=20, color=theme.TEXT),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                    ),
                    alignment=ft.Alignment.CENTER,
                    bgcolor=theme.BUDDY_SURFACE,
                    border_radius=20,
                    padding=22,
                ),
                ft.Text("Sonora is here.", size=15, weight=ft.FontWeight.BOLD, color=theme.TEXT),
                ft.Text(mood, size=11, color=theme.MUTED),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
        ),
        bgcolor=theme.PANEL,
        border=ft.Border.all(1, theme.BORDER),
        border_radius=22,
        padding=20,
    )
