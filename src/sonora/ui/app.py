
import flet as ft

from sonora import const
from sonora.ui.player import build_player


DEMO_TRACKS = [
    {
        "artist": "Portishead",
        "title": "Undenied",
        "album": "Portishead / 1997",
    },
    {
        "artist": "Radiohead",
        "title": "House of Cards",
        "album": "In Rainbows / 2007",
    },
    {
        "artist": "Massive Attack",
        "title": "Teardrop",
        "album": "Mezzanine / 1998",
    },
]


def main(page: ft.Page):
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

    state = {
        "track_index": 0,
        "is_playing": True,
        "progress": 38.0,
    }

    def render():
        track = DEMO_TRACKS[state["track_index"]]

        page.controls.clear()

        page.add(
            build_player(
                track=track,
                is_playing=state["is_playing"],
                progress=state["progress"],
                on_play_toggle=toggle_playback,
                on_previous=previous_track,
                on_next=next_track,
                on_seek=seek,
            )
        )

        page.update()

    def toggle_playback(e):
        state["is_playing"] = not state["is_playing"]
        render()

    def next_track(e):
        state["track_index"] = (
            state["track_index"] + 1
        ) % len(DEMO_TRACKS)

        state["progress"] = 0
        render()

    def previous_track(e):
        state["track_index"] = (
            state["track_index"] - 1
        ) % len(DEMO_TRACKS)

        state["progress"] = 0
        render()

    def seek(e):
        state["progress"] = float(e.control.value)

    render()


if __name__ == "__main__":
    ft.run(
        main,
        view=ft.AppView.FLET_APP,
    )
