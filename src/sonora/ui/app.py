# src/sonora/ui/app.py

from __future__ import annotations

import asyncio
from pathlib import Path

import flet as ft
from PIL import Image

from sonora.renderer.ascii_renderer import image_to_ascii
from sonora.renderer.scenes import get_scene, RACCOON_DUCK_FRAMES
from sonora.ui.panel import panel
from sonora.ui.scene_button import scene_button
from .theme import *


# ============================================================
# APPLICATION
# ============================================================

def main(page: ft.Page):

    page.title = "Sonora — Desktop Companion"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG
    page.padding = 22

    page.window.width = 1240
    page.window.height = 820
    page.window.min_width = 900
    page.window.min_height = 650

    page.fonts = {
        "Mono": "Consolas",
    }

    # File picker service
    file_picker = ft.FilePicker()
    page.services.append(file_picker)

    # Application state
    state = {
        "scene": "Romance",
        "image_path": None,
        "animating": False,
        "frame": 0,
        "width": 72,
    }


    
    # ========================================================
    # PREVIEW COMPONENTS
    # ========================================================

    preview = ft.Text(
        get_scene("Romance"),
        font_family="Mono",
        size=12,
        color="#D6C9FF",
        selectable=True,
        no_wrap=True,
    )

    scene_title = ft.Text(
        "ROMANCE / OUR LITTLE UNIVERSE",
        size=11,
        color=ACCENT,
        weight=ft.FontWeight.BOLD,
    )

    status_text = ft.Text(
        "SCENE READY  •  LOCAL RENDERER",
        size=10,
        color=MUTED,
    )

    image_label = ft.Text(
        "No image loaded",
        size=11,
        color=MUTED,
    )

    width_label = ft.Text(
        "ASCII width: 72 columns",
        size=11,
        color=MUTED,
    )

    # ========================================================
    # RENDERING
    # ========================================================

    def refresh_art(art: str, title: str | None = None):

        preview.value = art

        if title:
            scene_title.value = title.upper()

        page.update()

    # ========================================================
    # ANIMATION CONTROL
    # ========================================================

    def stop_animation():

        state["animating"] = False

        animate_button.content = "▶  Play animation"
        animate_button.icon = ft.Icons.PLAY_ARROW

        page.update()

    def choose_scene(name: str):

        stop_animation()

        state["scene"] = name
        state["image_path"] = None
        state["frame"] = 0

        art = get_scene(name)

        refresh_art(art, name)

        image_label.value = "Built-in scene"

        status_text.value = (
            f"{name.upper()}  •  BUILT-IN ASCII SCENE"
        )

        page.update()

    # ========================================================
    # ANIMATION BUTTON
    # ========================================================

    animate_button = ft.Button(
        content="▶  Play animation",
        icon=ft.Icons.PLAY_ARROW,
        style=ft.ButtonStyle(
            bgcolor=ACCENT,
            color="#171321",
            shape=ft.RoundedRectangleBorder(
                radius=11,
            ),
        ),
    )

    async def animate_scene(e):

        if state["animating"]:

            stop_animation()

            status_text.value = "ANIMATION PAUSED"

            page.update()

            return

        state["animating"] = True

        animate_button.content = "Ⅱ  Pause animation"
        animate_button.icon = ft.Icons.PAUSE

        page.update()

        while state["animating"]:

            scene = state["scene"]

            # Raccoon vs Duck
            if scene == "Raccoon vs Duck":

                state["frame"] = (
                    state["frame"] + 1
                ) % len(RACCOON_DUCK_FRAMES)

                art = get_scene(
                    scene,
                    state["frame"],
                )

                refresh_art(art)

            # Terminal Rain
            elif scene == "Terminal Rain":

                dots = [".", "·", "*", " "]

                phase = state["frame"] % len(dots)

                state["frame"] += 1

                art = get_scene(scene).replace(
                    ".       .",
                    f"{dots[phase]}       .",
                    1,
                )

                refresh_art(art)

            # Romance
            elif scene == "Romance":

                state["frame"] += 1

                heart = (
                    "♡"
                    if state["frame"] % 2
                    else "♥"
                )

                art = get_scene(scene).replace(
                    "♡",
                    heart,
                )

                status_text.value = (
                    "ROMANCE SCENE  •  GENTLE AMBIENCE"
                )

                refresh_art(art)

            else:

                status_text.value = (
                    "CUSTOM IMAGE  •  STATIC PREVIEW"
                )

                page.update()

            await asyncio.sleep(0.55)

        animate_button.content = "▶  Play animation"
        animate_button.icon = ft.Icons.PLAY_ARROW

        page.update()

    animate_button.on_click = animate_scene

    # ========================================================
    # IMAGE PICKER
    # ========================================================

    async def pick_image(e):

        selected_files = await file_picker.pick_files(
            dialog_title="Choose an image to convert to ASCII",
            allow_multiple=False,
            file_type=ft.FilePickerFileType.IMAGE,
        )

        if not selected_files:
            return

        image_path = selected_files[0].path

        if not image_path:

            status_text.value = (
                "Could not access the selected image path."
            )

            page.update()

            return

        try:

            with Image.open(image_path) as image:

                art = image_to_ascii(
                    image,
                    width=state["width"],
                )

            stop_animation()

            state["scene"] = "Custom image"
            state["image_path"] = image_path
            state["frame"] = 0

            refresh_art(
                art,
                Path(image_path).name,
            )

            image_label.value = Path(image_path).name

            status_text.value = (
                "IMAGE CONVERTED  •  PROCESSED LOCALLY"
            )

        except Exception as exc:

            status_text.value = (
                f"Image conversion failed: {exc}"
            )

        page.update()

    # ========================================================
    # ASCII WIDTH CONTROL
    # ========================================================

    async def update_width(e):

        state["width"] = int(e.control.value)

        width_label.value = (
            f"ASCII width: {state['width']} columns"
        )

        image_path = state["image_path"]

        if image_path:

            try:

                with Image.open(image_path) as image:

                    art = image_to_ascii(
                        image,
                        width=state["width"],
                    )

                refresh_art(art)

            except Exception as exc:

                status_text.value = (
                    f"Could not re-render image: {exc}"
                )

                page.update()

        else:

            page.update()

    # ========================================================
    # HEADER
    # ========================================================

    header = ft.Row(
        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "SONORA",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT,
                    ),
                    ft.Text(
                        "A little world on your desktop.",
                        size=11,
                        color=MUTED,
                    ),
                ],
                spacing=2,
            ),

            ft.Container(expand=True),

            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Container(
                            width=7,
                            height=7,
                            bgcolor="#78D6A5",
                            border_radius=10,
                        ),
                        ft.Text(
                            "V0.1.1  •  OFFLINE MODE",
                            size=10,
                            color="#B5C1D8",
                        ),
                    ],
                    spacing=8,
                ),
                bgcolor=PANEL_2,
                border_radius=20,
                padding=ft.Padding.symmetric(
                    horizontal=13,
                    vertical=9,
                ),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    # ========================================================
    # SCENE PREVIEW
    # ========================================================

    preview_card = panel(
        ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Column(
                            controls=[
                                scene_title,
                                status_text,
                            ],
                            spacing=5,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.TERMINAL,
                            color=ACCENT,
                            size=20,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                ft.Container(
                    content=ft.Column(
                        controls=[preview],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        scroll=ft.ScrollMode.AUTO,
                    ),
                    bgcolor="#070910",
                    border=ft.Border.all(
                        width=1,
                        color="#242A3B",
                    ),
                    border_radius=14,
                    padding=18,
                    expand=True,
                ),

                ft.Row(
                    controls=[
                        ft.Text(
                            "RENDER SURFACE",
                            size=9,
                            color=MUTED,
                        ),

                        ft.Container(expand=True),

                        ft.Text(
                            "MONOSPACE / ASCII",
                            size=9,
                            color=ACCENT,
                        ),
                    ],
                ),
            ],
            expand=True,
            spacing=14,
        ),
        padding=18,
        expand=True,
    )

    # ========================================================
    # WORLD CONTROLS
    # ========================================================

    scene_controls = panel( 
        ft.Column(
            controls=[
                ft.Text(
                    "WORLDS",
                    size=11,
                    color=MUTED,
                    weight=ft.FontWeight.BOLD,
                ),

                scene_button(
                    "Romance",
                    ft.Icons.FAVORITE_BORDER,
                    lambda e: choose_scene("Romance"),
                ),

                scene_button(
                    "Raccoon vs Duck",
                    ft.Icons.SPORTS_MARTIAL_ARTS,
                    lambda e: choose_scene("Raccoon vs Duck"),
                ),

                scene_button(
                    "Terminal Rain",
                    ft.Icons.TERMINAL,
                    lambda e: choose_scene("Terminal Rain"),
                ),

                ft.Divider(color=BORDER),

                ft.Text(
                    "CUSTOM IMAGE",
                    size=11,
                    color=MUTED,
                    weight=ft.FontWeight.BOLD,
                ),

                scene_button(
                    "Load image → ASCII",
                    ft.Icons.ADD_PHOTO_ALTERNATE,
                    pick_image,
                ),

                image_label,

                width_label,

                ft.Slider(
                    min=32,
                    max=110,
                    divisions=13,
                    value=72,
                    on_change=update_width,
                ),

                ft.Divider(color=BORDER),

                animate_button,

                ft.Text(
                    "Spotify, pixel sprites and audio reactions "
                    "arrive in later milestones.",
                    size=10,
                    color=MUTED,
                ),
            ],
            spacing=11,
        ),
        padding=16,
    )

    # ========================================================
    # COMPANION
    # ========================================================

    companion_card = panel( 
        ft.Column(
            controls=[
                ft.Text(
                    "COMPANION",
                    size=11,
                    color=MUTED,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "(\\_/)",
                                font_family="Mono",
                                size=25,
                                color=ACCENT,
                            ),

                            ft.Text(
                                "( •ᴗ• )",
                                font_family="Mono",
                                size=22,
                                color=TEXT,
                            ),

                            ft.Text(
                                "/ > ♡",
                                font_family="Mono",
                                size=18,
                                color=CYAN,
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=0,
                    ),
                    bgcolor="#1A1930",
                    border_radius=16,
                    padding=18,
                ),

                ft.Text(
                    "Your little desktop friend.",
                    size=12,
                    color=TEXT,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Currently chilling. Waiting for a soundtrack.",
                    size=10,
                    color=MUTED,
                ),

                ft.Divider(color=BORDER),

                ft.Text(
                    "NOW PLAYING",
                    size=10,
                    color=MUTED,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Icon(
                                ft.Icons.MUSIC_NOTE,
                                color=ACCENT,
                                size=22,
                            ),
                            bgcolor=PANEL_2,
                            border_radius=9,
                            padding=10,
                        ),

                        ft.Column(
                            controls=[
                                ft.Text(
                                    "No Spotify connection",
                                    size=11,
                                    color=TEXT,
                                    weight=ft.FontWeight.BOLD,
                                ),

                                ft.Text(
                                    "v0.1.1 preview mode",
                                    size=10,
                                    color=MUTED,
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Text(
                    "SCENE DISPLAY",
                    size=10,
                    color=MUTED,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.WIDGETS_OUTLINED,
                            color=CYAN,
                            size=16,
                        ),

                        ft.Text(
                            "Embedded preview",
                            size=10,
                            color=TEXT,
                        ),
                    ],
                    spacing=8,
                ),

                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.OPEN_IN_NEW,
                            color=MUTED,
                            size=16,
                        ),

                        ft.Text(
                            "Floating overlay — planned",
                            size=10,
                            color=MUTED,
                        ),
                    ],
                    spacing=8,
                ),
            ],
            spacing=12,
        ),
        padding=16,
    )

    # ========================================================
    # MAIN PAGE LAYOUT
    # ========================================================

    page.add(
        ft.Column(
            controls=[
                header,

                ft.Container(height=8),

                ft.Row(
                    controls=[
                        ft.Container(
                            content=preview_card,
                            expand=7,
                        ),

                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    scene_controls,
                                    companion_card,
                                ],
                                spacing=14,
                            ),
                            expand=4,
                        ),
                    ],
                    expand=True,
                    vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                    spacing=14,
                ),

                ft.Row(
                    controls=[
                        ft.Text(
                            "SONORA / EXPERIMENTAL DESKTOP COMPANION",
                            size=9,
                            color=MUTED,
                        ),

                        ft.Container(expand=True),

                        ft.Text(
                            "MADE FOR LITTLE MOMENTS",
                            size=9,
                            color=ACCENT,
                        ),
                    ],
                ),
            ],
            expand=True,
            spacing=10,
        )
    )


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    ft.run(main)