from pathlib import Path
import sys

# Allows running `flet run main.py` directly from the project root.
sys.path.insert(0, str(Path(__file__).parent / "src"))

import flet as ft
from sonora.ui.app import main

if __name__ == "__main__":
    ft.run(main)
