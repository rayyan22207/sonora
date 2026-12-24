
import flet as ft

from sonora import const


def build_player(
    track,
    is_playing,
    progress,
    on_play_toggle,
    on_previous,
    on_next,
    on_seek,
):
    # Top draggable header
    header = ft.WindowDragArea(
        maximizable=False,
        content=ft.Container(
            width=const.WINDOW_WIDTH,
            height=const.HEADER_HEIGHT,
            bgcolor=const.ACCENT,
            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(
                        "SONORA. / DESKTOP PLAYER",
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color=const.TEXT,
                    ),
                    ft.Text(
                        "DRAG TO MOVE ↗",
                        size=9,
                        weight=ft.FontWeight.BOLD,
                        color=const.TEXT,
                    ),
                ],
            ),
        ),
    )

    # Left navigation rail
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

    # Track information
    track_information = ft.Column(
        spacing=1,
        controls=[
            ft.Text(
                "NOW PLAYING / 001",
                size=const.LABEL_SIZE,
                weight=ft.FontWeight.BOLD,
                color=const.MUTED,
            ),
            ft.Text(
                track["title"],
                size=const.TITLE_SIZE,
                weight=ft.FontWeight.BOLD,
                color=const.TEXT,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
            ),
            ft.Text(
                track["artist"],
                size=const.ARTIST_SIZE + 2,
                weight=ft.FontWeight.BOLD,
                color=const.MUTED,
            ),
        ],
    )

    # Secondary actions (visual placeholders for now)
    secondary_actions = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
        controls=[
            ft.Icon(ft.Icons.FAVORITE_BORDER, color=const.TEXT, size=23),
            ft.Icon(ft.Icons.REPEAT, color=const.TEXT, size=23),
            ft.Icon(ft.Icons.QUEUE_MUSIC, color=const.TEXT, size=23),
            ft.Icon(ft.Icons.VOLUME_UP, color=const.TEXT, size=23),
        ],
    )

    # Seek bar
    progress_section = ft.Column(
        spacing=0,
        controls=[
            ft.Slider(
                min=0,
                max=100,
                value=progress,
                active_color=const.ACCENT,
                inactive_color="#BDBDB5",
                thumb_color=const.ACCENT,
                on_change=on_seek,
            ),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text("DEMO", size=9, color=const.TEXT),
                    ft.Text("SEEK", size=9, color=const.TEXT),
                ],
            ),
        ],
    )

    # Main playback controls
    playback_controls = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
        controls=[
            ft.IconButton(
                icon=ft.Icons.SKIP_PREVIOUS,
                icon_color=const.TEXT,
                icon_size=26,
                on_click=on_previous,
            ),
            ft.IconButton(
                icon=(
                    ft.Icons.PAUSE
                    if is_playing
                    else ft.Icons.PLAY_ARROW
                ),
                icon_color=const.TEXT,
                icon_size=34,
                on_click=on_play_toggle,
            ),
            ft.IconButton(
                icon=ft.Icons.SKIP_NEXT,
                icon_color=const.TEXT,
                icon_size=26,
                on_click=on_next,
            ),
        ],
    )

    # Central playback panel
    main_panel = ft.Container(
        width=const.MAIN_PANEL_WIDTH,
        height=const.PLAYER_HEIGHT,
        bgcolor=const.SURFACE,
        border=ft.Border(
            right=ft.BorderSide(
                const.BORDER_WIDTH,
                const.BORDER,
            )
        ),
        padding=const.PANEL_PADDING,
        content=ft.Column(
            spacing=8,
            controls=[
                track_information,
                ft.Divider(
                    height=1,
                    thickness=1,
                    color=const.BORDER,
                ),
                secondary_actions,
                progress_section,
                playback_controls,
            ],
        ),
    )

    # Artwork panel
    artwork = ft.Container(
        width=const.ARTWORK_PANEL_WIDTH,
        height=const.PLAYER_HEIGHT,
        bgcolor=const.SURFACE,
        padding=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Container(
            width=const.ARTWORK_SIZE,
            height=const.ARTWORK_SIZE,
            bgcolor=const.SURFACE_DARK,
            border=ft.Border.all(
                const.BORDER_WIDTH,
                const.BORDER,
            ),
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Image(
                src=const.DEFAULT_ARTWORK,
                width=const.ARTWORK_SIZE,
                height=const.ARTWORK_SIZE,
                fit=ft.BoxFit.COVER,
            ),
        ),
    )

    body = ft.Row(
        spacing=0,
        controls=[
            sidebar,
            main_panel,
            artwork,
        ],
    )

    return ft.Column(
        width=const.WINDOW_WIDTH,
        spacing=0,
        controls=[
            header,
            body,
        ],
    )
