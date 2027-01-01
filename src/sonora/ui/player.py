"""Brutalist Spotify player presentation."""

import flet as ft

from sonora import const


def format_time(milliseconds: int) -> str:
    seconds = max(0, milliseconds // 1000)
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def build_player(
    track,
    is_playing,
    progress_ms,
    duration_ms,
    connected,
    status_message,
    on_connect,
    on_refresh,
    on_play_pause,
    on_previous,
    on_next,
    on_seek,
    on_minimize,
    on_close,
):
    # Drag only the title region; window buttons remain clickable.
    title_drag = ft.WindowDragArea(
        maximizable=False,
        content=ft.Container(
            expand=True,
            height=const.HEADER_HEIGHT,
            alignment=ft.Alignment.CENTER_LEFT,
            content=ft.Text(
                "SONORA. / DESKTOP PLAYER",
                size=10,
                weight=ft.FontWeight.BOLD,
                color=const.TEXT,
            ),
        ),
    )

    header = ft.Container(
        width=const.WINDOW_WIDTH,
        height=const.HEADER_HEIGHT,
        bgcolor=const.ACCENT,
        padding=ft.Padding.symmetric(horizontal=10),
        content=ft.Row(
            spacing=6,
            controls=[
                title_drag,
                ft.Text("DRAG ↗", size=8, weight=ft.FontWeight.BOLD, color=const.TEXT),
                ft.IconButton(
                    icon=ft.Icons.MINIMIZE,
                    icon_size=15,
                    icon_color=const.TEXT,
                    tooltip="Minimize",
                    on_click=on_minimize,
                ),
                ft.IconButton(
                    icon=ft.Icons.CLOSE,
                    icon_size=15,
                    icon_color=const.TEXT,
                    tooltip="Close Sonora",
                    on_click=on_close,
                ),
            ],
        ),
    )

    # Sidebar is intentionally navigation-only for this first Spotify pass.
    sidebar = ft.Container(
        width=const.SIDEBAR_WIDTH,
        height=const.PLAYER_HEIGHT,
        bgcolor=const.BACKGROUND,
        padding=ft.Padding.symmetric(vertical=12),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.HEADPHONES, color=const.TEXT_LIGHT, size=20),
                ft.Icon(ft.Icons.MUSIC_NOTE, color=const.ACCENT, size=21),
                ft.Icon(ft.Icons.QUEUE_MUSIC, color=const.TEXT_LIGHT, size=20),
                ft.Icon(ft.Icons.SETTINGS, color=const.TEXT_LIGHT, size=19),
            ],
        ),
    )

    if track:
        title = track.get("name", "Unknown track")
        artists = ", ".join(a.get("name", "") for a in track.get("artists", []))
        album = track.get("album", {})
        images = album.get("images", [])
        artwork_url = images[0].get("url") if images else None
        duration_ms = duration_ms or track.get("duration_ms", 0)
    else:
        title = "Nothing playing"
        artists = "Start playback on Spotify"
        album = {}
        artwork_url = None
        duration_ms = duration_ms or 1

    track_information = ft.Column(
        spacing=2,
        controls=[
            ft.Text(
                "SPOTIFY CONNECTED" if connected else "SPOTIFY / NOT CONNECTED",
                size=const.LABEL_SIZE,
                weight=ft.FontWeight.BOLD,
                color=const.MUTED,
            ),
            ft.Text(
                title,
                size=const.TITLE_SIZE,
                weight=ft.FontWeight.BOLD,
                color=const.TEXT,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
            ),
            ft.Text(
                artists,
                size=const.ARTIST_SIZE + 2,
                weight=ft.FontWeight.BOLD,
                color=const.MUTED,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
            ),
        ],
    )

    secondary_actions = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
        controls=[
            ft.Icon(ft.Icons.FAVORITE_BORDER, color=const.TEXT, size=21),
            ft.Icon(ft.Icons.REPEAT, color=const.TEXT, size=21),
            ft.Icon(ft.Icons.QUEUE_MUSIC, color=const.TEXT, size=21),
            ft.Icon(ft.Icons.VOLUME_UP, color=const.TEXT, size=21),
        ],
    )

    progress_section = ft.Column(
        spacing=0,
        controls=[
            ft.Slider(
                min=0,
                max=max(1, duration_ms),
                value=min(progress_ms, max(1, duration_ms)),
                active_color=const.ACCENT,
                inactive_color="#BDBDB5",
                thumb_color=const.ACCENT,
                on_change_end=on_seek,
                disabled=not connected or track is None,
            ),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(format_time(progress_ms), size=9, color=const.TEXT),
                    ft.Text(format_time(duration_ms), size=9, color=const.TEXT),
                ],
            ),
        ],
    )

    playback_controls = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
        controls=[
            ft.IconButton(
                icon=ft.Icons.SKIP_PREVIOUS,
                icon_color=const.TEXT,
                icon_size=25,
                on_click=on_previous,
                disabled=not connected,
            ),
            ft.IconButton(
                icon=ft.Icons.PAUSE if is_playing else ft.Icons.PLAY_ARROW,
                icon_color=const.TEXT,
                icon_size=34,
                on_click=on_play_pause,
                disabled=not connected,
            ),
            ft.IconButton(
                icon=ft.Icons.SKIP_NEXT,
                icon_color=const.TEXT,
                icon_size=25,
                on_click=on_next,
                disabled=not connected,
            ),
        ],
    )

    connection_action = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Text(
                status_message,
                size=8,
                color=const.MUTED,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
                expand=True,
            ),
            ft.TextButton(
                "REFRESH" if connected else "CONNECT SPOTIFY",
                on_click=on_refresh if connected else on_connect,
                style=ft.ButtonStyle(color=const.TEXT),
            ),
        ],
    )

    main_panel = ft.Container(
        width=const.MAIN_PANEL_WIDTH,
        height=const.PLAYER_HEIGHT,
        bgcolor=const.SURFACE,
        border=ft.Border(
            right=ft.BorderSide(const.BORDER_WIDTH, const.BORDER)
        ),
        padding=const.PANEL_PADDING,
        content=ft.Column(
            spacing=5,
            controls=[
                track_information,
                ft.Divider(height=1, thickness=1, color=const.BORDER),
                secondary_actions,
                progress_section,
                playback_controls,
                connection_action,
            ],
        ),
    )

    artwork_content = (
        ft.Image(
            src=artwork_url,
            width=const.ARTWORK_SIZE,
            height=const.ARTWORK_SIZE,
            fit=ft.BoxFit.COVER,
        )
        if artwork_url
        else ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("SONORA", size=19, weight=ft.FontWeight.BOLD, color=const.TEXT_LIGHT),
                ft.Text("NO ARTWORK", size=8, color=const.TEXT_LIGHT),
            ],
        )
    )

    artwork_panel = ft.Container(
        width=const.ARTWORK_PANEL_WIDTH,
        height=const.PLAYER_HEIGHT,
        bgcolor=const.SURFACE,
        padding=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Container(
            width=const.ARTWORK_SIZE,
            height=const.ARTWORK_SIZE,
            bgcolor=const.SURFACE_DARK,
            border=ft.Border.all(const.BORDER_WIDTH, const.BORDER),
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=artwork_content,
        ),
    )

    return ft.Column(
        width=const.WINDOW_WIDTH,
        spacing=0,
        controls=[
            header,
            ft.Row(
                spacing=0,
                controls=[sidebar, main_panel, artwork_panel],
            ),
        ],
    )
