"""Painter for shapes that are made of very many points."""

from collections.abc import Iterable

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, FloatArray
from mathscape.themes import Gradient

# Empty space around the shape, as a share of its size.
PADDING = 0.05

# How strongly thin areas are lifted compared to crowded ones.
CONTRAST = 4.0

# Values at or above this share of all visited pixels get the brightest color,
# so that a few very crowded pixels do not make the rest dark.
BRIGHTEST_PERCENTILE = 99.7


def paint_density(
    batches: Iterable[tuple[FloatArray, FloatArray]], canvas: Canvas, gradient: Gradient
) -> Image.Image:
    """Paint how many points land on each pixel.

    Args:
        batches: Groups of points, each as x and y arrays. The first group
            decides the framing, so it must cover the whole shape.
        canvas: Size of the picture.
        gradient: Colors to use.

    Returns:
        The finished picture.

    Raises:
        ValueError: If there are no points, or if they all lie in one spot.
    """
    width, height = canvas.draw_width, canvas.draw_height
    counts = np.zeros(width * height)
    frame = None
    for x, y in batches:
        if frame is None:
            frame = _fit(x, y, width, height)
        scale, center_x, center_y = frame
        columns = ((x - center_x) * scale + width / 2).astype(np.int64)
        rows = (height / 2 - (y - center_y) * scale).astype(np.int64)
        inside = (columns >= 0) & (columns < width) & (rows >= 0) & (rows < height)
        pixels = rows[inside] * width + columns[inside]
        counts += np.bincount(pixels, minlength=counts.size)
    if frame is None:
        raise ValueError("the shape has no points")

    values = _brightness(counts) ** gradient.gamma
    colors = (gradient.colormap()(values)[:, :3] * 255).astype(np.uint8)
    return canvas.finish(colors.reshape(height, width, 3))


def _fit(x: FloatArray, y: FloatArray, width: int, height: int) -> tuple[float, float, float]:
    """Find the pixels per unit and the center that fit all points in the picture."""
    size_x, size_y = np.ptp(x), np.ptp(y)
    if max(size_x, size_y) < 1e-6:
        raise ValueError("the points all land on one spot; try other values")
    room = 1 + 2 * PADDING
    # The tiny extra avoids dividing by zero when all points lie on one line.
    scale = min(width / (size_x * room + 1e-12), height / (size_y * room + 1e-12))
    return float(scale), float(x.min() + x.max()) / 2, float(y.min() + y.max()) / 2


def _brightness(counts: FloatArray) -> FloatArray:
    """Turn point counts into values from 0 to 1 on a logarithmic scale."""
    # Comparing with the average makes the look independent of the picture size
    # and of the number of points.
    density = counts / counts[counts > 0].mean()
    values = np.log1p(CONTRAST * density)
    return np.minimum(values / np.percentile(values[counts > 0], BRIGHTEST_PERCENTILE), 1.0)
