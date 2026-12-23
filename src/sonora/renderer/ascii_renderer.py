from __future__ import annotations

from PIL import Image, ImageOps

DEFAULT_RAMP = " .'`^\",:;Il!i~+_-?][}{1)(|\\/*tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"


def image_to_ascii(
    image: Image.Image,
    width: int = 72,
    ramp: str = DEFAULT_RAMP,
    invert: bool = False,
) -> str:
    """Convert an image to monospace ASCII, correcting for tall character cells."""
    if width < 8:
        raise ValueError("width must be at least 8")
    if len(ramp) < 2:
        raise ValueError("ramp must contain at least two characters")

    image = ImageOps.exif_transpose(image).convert("L")
    aspect = image.height / max(image.width, 1)
    # Typical terminal glyphs are roughly twice as tall as they are wide.
    height = max(1, int(width * aspect * 0.48))
    image = image.resize((width, height), Image.Resampling.LANCZOS)

    pixels = list(image.getdata())
    if invert:
        pixels = [255 - p for p in pixels]

    last = len(ramp) - 1
    rows = []
    for y in range(height):
        start = y * width
        row = "".join(ramp[min(last, int((value / 255) * last))] for value in pixels[start:start + width])
        rows.append(row)
    return "\n".join(rows)


def load_image_as_ascii(path: str, width: int = 72, ramp: str = DEFAULT_RAMP) -> str:
    with Image.open(path) as image:
        return image_to_ascii(image, width=width, ramp=ramp)
