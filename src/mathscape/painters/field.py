"""Painter for shapes that give one value for each pixel."""

from collections.abc import Callable

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, ComplexArray, FloatArray
from mathscape.themes import Gradient

# Half of the visible width at zoom 1.
BASE_HALF_WIDTH = 1.6

# The picture is computed in strips of about this many pixels. Small strips fit
# in the CPU cache, which is two to three times faster than one large array.
STRIP_PIXELS = 65_536


def paint_field(
    values_at: Callable[[ComplexArray], FloatArray],
    canvas: Canvas,
    gradient: Gradient,
    *,
    center: complex = 0j,
    zoom: float = 1.0,
) -> Image.Image:
    """Paint a picture from a function that gives each point a value.

    Args:
        values_at: Function that takes points of the plane, as complex numbers,
            and returns a value from 0 to 1 for each of them.
        canvas: Size of the picture.
        gradient: Colors to use.
        center: Point in the middle of the picture.
        zoom: Magnification. 2 shows half the width of 1.

    Returns:
        The finished picture.
    """
    half_width = BASE_HALF_WIDTH / zoom
    half_height = half_width * canvas.draw_height / canvas.draw_width
    real = np.linspace(center.real - half_width, center.real + half_width, canvas.draw_width)
    imag = np.linspace(center.imag + half_height, center.imag - half_height, canvas.draw_height)

    colormap = gradient.colormap()
    pixels = np.empty((canvas.draw_height, canvas.draw_width, 3), dtype=np.uint8)
    strip_rows = max(1, STRIP_PIXELS // canvas.draw_width)
    for start in range(0, canvas.draw_height, strip_rows):
        rows = slice(start, start + strip_rows)
        values = values_at(real + 1j * imag[rows, np.newaxis])
        pixels[rows] = colormap(values**gradient.gamma)[..., :3] * 255
    return canvas.finish(pixels)
