"""Mini-player presentation component."""

import flet as ft

from sonora.services.player import PlayerState
from sonora.ui import theme


def format_time(seconds: int) -> str:
    minutes, remainder = divmod(max(0, seconds), 60)
    return f"{minutes}:{remainder:02d}"


def build_player(
    state: PlayerState,
    on_previous,
    on_toggle,
    on_next,
    on_seek,
    on_volume,
) -> ft.Control:
    """Build the player card. Playback logic stays outside this component."""
    track = state.current_track

    artwork = ft.Container(
        content=ft.Row(
            controls=[ft.Icon(ft.Icons.MUSIC_NOTE, size=34, color=theme.TEXT)],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=88,
        height=88,
        bgcolor=theme.ARTWORK,
        border_radius=14,
    )

    track_details = ft.Column(
        controls=[
            ft.Text(track.title, size=17, weight=ft.FontWeight.BOLD, color=theme.TEXT),
            ft.Text(track.artist, size=12, color=theme.MUTED),
            ft.Text("LOCAL DEMO QUEUE", size=9, color=theme.ACCENT),
        ],
        spacing=4,
        expand=True,
    )

    progress_control = ft.Slider(
        min=0,
        max=track.duration_seconds,
        value=state.position_seconds,
        on_change=on_seek,
        active_color=theme.ACCENT,
        inactive_color=theme.BORDER,
    )

    transport = ft.Row(
        controls=[
            ft.IconButton(icon=ft.Icons.SKIP_PREVIOUS, on_click=on_previous),
            ft.IconButton(
                icon=ft.Icons.PAUSE if state.is_playing else ft.Icons.PLAY_ARROW,
                icon_size=30,
                on_click=on_toggle,
            ),
            ft.IconButton(icon=ft.Icons.SKIP_NEXT, on_click=on_next),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=18,
    )

    volume_control = ft.Row(
        controls=[
            ft.Icon(ft.Icons.VOLUME_DOWN, color=theme.MUTED, size=16),
            ft.Slider(
                min=0,
                max=1,
                value=state.volume,
                on_change=on_volume,
                width=110,
                active_color=theme.ACCENT,
            ),
            ft.Icon(ft.Icons.VOLUME_UP, color=theme.MUTED, size=16),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=4,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(controls=[artwork, track_details], spacing=16),
                ft.Column(
                    controls=[
                        progress_control,
                        ft.Row(
                            controls=[
                                ft.Text(format_time(state.position_seconds), size=10, color=theme.MUTED),
                                ft.Container(expand=True),
                                ft.Text(format_time(track.duration_seconds), size=10, color=theme.MUTED),
                            ],
                        ),
                    ],
                    spacing=0,
                ),
                transport,
                volume_control,
            ],
            spacing=14,
        ),
        bgcolor=theme.PANEL,
        border=ft.Border.all(width=1, color=theme.BORDER),
        border_radius=22,
        padding=22,
    )
