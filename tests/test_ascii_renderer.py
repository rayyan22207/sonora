from PIL import Image

from sonora.renderer.ascii_renderer import image_to_ascii


def test_image_to_ascii_returns_text():
    image = Image.new("RGB", (32, 16), color="white")
    result = image_to_ascii(image, width=32)
    assert isinstance(result, str)
    assert len(result.splitlines()) > 0
    assert all(len(line) == 32 for line in result.splitlines())


def test_image_to_ascii_rejects_too_small_width():
    image = Image.new("RGB", (10, 10), color="black")
    try:
        image_to_ascii(image, width=4)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
