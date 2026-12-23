import flet as ft
from .theme import *

def panel( content, padding=18, expand=False):

        return ft.Container(
            content=content,
            bgcolor=PANEL,
            border=ft.Border.all(
                width=1,
                color=BORDER,
            ),
            border_radius=18,
            padding=padding,
            expand=expand,
        )