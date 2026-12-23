import flet as ft
from .theme import *
def scene_button( label, icon, callback):

        return ft.Button(
            content=label,
            icon=icon,
            on_click=callback,
            style=ft.ButtonStyle(
                bgcolor=PANEL_2,
                color=TEXT,
                shape=ft.RoundedRectangleBorder(
                    radius=10,
                ),
            ),
        )
