"""Painter for shapes that are made of lines."""

import math
from collections.abc import Sequence

import numpy as np
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from PIL import Image, ImageFilter

from mathscape.canvas import Canvas, FloatArray
from mathscape.numeric import rotate
from mathscape.themes import LineColors

# Line widths and point sizes below were tuned on a 3840x2160 drawing at this DPI.
REFERENCE_DPI = 100
REFERENCE_PIXELS = 3840 * 2160

# Percentiles of the positions that must be visible. Without the outermost 0.5 %
# on each side, a few wide loops do not shrink everything else.
FULL_RANGE = (0.0, 100.0)
MAIN_PART = (0.5, 99.5)
X_PADDING = 0.06
Y_PADDING = 0.08

AXIS_TICKS = 7
# Half the length of a tick, as a share of the width of the shape.
TICK_HALF_WIDTH = 0.015

GLOW_RADIUS = 7
# Size relative to GLOW_RADIUS and opacity of each soft ring, outside first.
GLOW_HALOS = ((4.0, 0.07), (2.5, 0.12))


def paint_curves(
    x: FloatArray,
    y: FloatArray,
    canvas: Canvas,
    colors: LineColors,
    *,
    rotation: float = 0.0,
    keep_proportions: bool = False,
    trim_outliers: bool = False,
    show_axis: bool = False,
    glow_positions: Sequence[tuple[int, float]] = (),
) -> Image.Image:
    """Draw lines that fill the picture.

    Args:
        x: Horizontal positions, as an array of shape (lines, points).
        y: Vertical positions, in the same shape.
        canvas: Size of the picture.
        colors: Colors to use.
        rotation: Counter-clockwise rotation in degrees.
        keep_proportions: Keep circles round if true. If false, stretch the lines
            until they fill the picture in both directions.
        trim_outliers: Let the outermost 0.5 % of the lines leave the picture.
        show_axis: Draw a faint vertical axis with ticks through x = 0.
        glow_positions: Up to two glowing points. Each is a line number and a
            position along that line from 0 to 1.

    Returns:
        The finished picture.
    """
    figure = _create_figure(canvas, colors)
    axes = figure.add_axes((0, 0, 1, 1))
    axes.set_axis_off()

    rotated_x, rotated_y = rotate(x, y, rotation)
    percentiles = MAIN_PART if trim_outliers else FULL_RANGE
    x_limits = _padded_limits(rotated_x, X_PADDING, percentiles)
    y_limits = _padded_limits(rotated_y, Y_PADDING, percentiles)
    if keep_proportions:
        x_limits, y_limits = _equal_scale(x_limits, y_limits, canvas)
    axes.set_xlim(x_limits)
    axes.set_ylim(y_limits)

    if show_axis:
        _draw_axis(axes, x, y, rotation, percentiles, colors)
    _draw_lines(axes, rotated_x, rotated_y, colors)
    _draw_glows(axes, rotated_x, rotated_y, colors, glow_positions)

    agg = FigureCanvasAgg(figure)
    agg.draw()
    image = canvas.finish(np.asarray(agg.buffer_rgba()))
    # Shrinking softens the thin lines a little; this brings the edges back.
    return image.filter(ImageFilter.UnsharpMask(radius=0.5, percent=45, threshold=2))


def _create_figure(canvas: Canvas, colors: LineColors) -> Figure:
    """Create an empty figure at the enlarged drawing size."""
    width, height = canvas.draw_width, canvas.draw_height
    # Matplotlib measures lines and points in physical units. Tying the DPI to
    # the drawing size keeps their proportions the same at every resolution.
    dpi = REFERENCE_DPI * math.sqrt(width * height / REFERENCE_PIXELS)
    # Matplotlib rounds the pixel size down. The tiny extra keeps 2560 from
    # turning into 2559.999... and losing a column.
    figsize = ((width + 1e-9) / dpi, (height + 1e-9) / dpi)
    return Figure(figsize=figsize, dpi=dpi, facecolor=colors.background)


def _padded_limits(
    values: FloatArray, padding: float, percentiles: tuple[float, float]
) -> tuple[float, float]:
    """Return the range of the values, widened by a share of its length."""
    low, high = np.percentile(values, percentiles)
    margin = (high - low) * padding
    return float(low - margin), float(high + margin)


def _equal_scale(
    x_limits: tuple[float, float], y_limits: tuple[float, float], canvas: Canvas
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Widen one of the ranges until both directions have the same scale."""
    (left, right), (bottom, top) = x_limits, y_limits
    unit = max((right - left) / canvas.width, (top - bottom) / canvas.height)
    x_center, y_center = (left + right) / 2, (bottom + top) / 2
    half_width, half_height = unit * canvas.width / 2, unit * canvas.height / 2
    return (
        (x_center - half_width, x_center + half_width),
        (y_center - half_height, y_center + half_height),
    )


def _draw_axis(
    axes: Axes,
    x: FloatArray,
    y: FloatArray,
    rotation: float,
    percentiles: tuple[float, float],
    colors: LineColors,
) -> None:
    """Draw the faint vertical axis and its ticks."""
    left, right = _padded_limits(x, X_PADDING, percentiles)
    bottom, top = _padded_limits(y, Y_PADDING, percentiles)
    tick = (right - left) * TICK_HALF_WIDTH

    segments = [((0.0, 0.0), (bottom, top), 0.9)]
    segments += [
        ((-tick, tick), (level, level), 0.8) for level in np.linspace(bottom, top, AXIS_TICKS)
    ]
    for segment_x, segment_y, alpha in segments:
        axes.plot(
            *rotate(np.array(segment_x), np.array(segment_y), rotation),
            color=colors.axis,
            linewidth=1.0,
            alpha=alpha,
            zorder=0,
        )


def _draw_lines(axes: Axes, x: FloatArray, y: FloatArray, colors: LineColors) -> None:
    """Draw every line, switching between the two line colors."""
    for index, (line_x, line_y) in enumerate(zip(x, y, strict=True)):
        axes.plot(
            line_x,
            line_y,
            color=colors.lines[index % 2],
            linewidth=1.25,
            alpha=0.9,
            solid_capstyle="round",
            solid_joinstyle="round",
            zorder=2,
        )


def _draw_glows(
    axes: Axes,
    x: FloatArray,
    y: FloatArray,
    colors: LineColors,
    positions: Sequence[tuple[int, float]],
) -> None:
    """Mark points on the lines with a soft glow."""
    lines, points = x.shape
    for (line, position), color in zip(positions, colors.glows, strict=False):
        point = min(line, lines - 1), int(points * position)
        for size, alpha in GLOW_HALOS:
            axes.scatter(
                x[point],
                y[point],
                s=(GLOW_RADIUS * size) ** 2,
                color=color,
                alpha=alpha,
                linewidths=0,
                zorder=5,
            )
        axes.scatter(x[point], y[point], s=GLOW_RADIUS**2, color=color, edgecolors="none", zorder=6)
