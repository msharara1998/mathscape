"""Shared code for fractals that ask how fast each point flies away."""

from abc import abstractmethod
from dataclasses import dataclass
from typing import ClassVar

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, ComplexArray, FloatArray
from mathscape.options import complex_number, number, option, whole_number
from mathscape.painters import paint_field
from mathscape.shapes.base import Shape
from mathscape.themes import Theme

# Far larger than the 2.0 needed to detect escape: the extra iterations make
# the smooth coloring free of visible bands.
BAILOUT = 256.0


@dataclass(frozen=True, slots=True, kw_only=True)
class EscapeTimeShape(Shape):
    """A fractal made by repeating z -> z^2 + c.

    Attributes:
        inside_value: Value from 0 to 1 for points that never fly away.
    """

    inside_value: ClassVar[float]

    center: complex = option(0j, "point in the middle of the picture", complex_number())
    zoom: float = option(1.0, "how close to look; 2 is twice as close", number(1e-3, 1e12))
    iterations: int | None = option(
        None,
        "level of detail; use more when you zoom in (default: chosen by the theme)",
        whole_number(1, 100_000),
    )

    @abstractmethod
    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray | complex]:
        """Choose the first z and the c for each point of the picture.

        Args:
            points: Points of the plane.

        Returns:
            The first z in the shape of ``points``, and c either in the same
            shape or as one number for all points.
        """

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the fractal. See the base class."""
        iterations = self.iterations or theme.gradient.iterations

        def values_at(points: ComplexArray) -> FloatArray:
            z, c = self.start(points)
            return escape_values(
                z, c, iterations, smooth=theme.gradient.smooth, inside_value=self.inside_value
            )

        return paint_field(values_at, canvas, theme.gradient, center=self.center, zoom=self.zoom)


def escape_values(
    z: ComplexArray,
    c: ComplexArray | complex,
    iterations: int,
    *,
    smooth: bool,
    inside_value: float,
) -> FloatArray:
    """Measure how long each point stays close under z -> z^2 + c.

    Args:
        z: Starting values.
        c: The number that is added, one for all points or one for each.
        iterations: Points that stay close this long count as inside.
        smooth: Return in-between values if true, whole steps if false.
        inside_value: Value for the points inside.

    Returns:
        Values from 0 (flies away at once) to 1, in the shape of ``z``.
    """
    shape = z.shape
    values = np.full(z.size, inside_value * iterations)
    # Only points that have not escaped yet are repeated.
    active = np.arange(z.size)
    z = z.ravel()
    if isinstance(c, np.ndarray):
        c = c.ravel()

    for iteration in range(1, iterations + 1):
        z = z * z + c
        distance = np.abs(z)
        escaped = distance > BAILOUT
        if not escaped.any():
            continue

        if smooth:
            values[active[escaped]] = iteration - np.log2(np.log(distance[escaped]))
        else:
            values[active[escaped]] = iteration
        active = active[~escaped]
        z = z[~escaped]
        if isinstance(c, np.ndarray):
            c = c[~escaped]
        if active.size == 0:
            break

    return np.clip(values / iterations, 0.0, 1.0).reshape(shape)
