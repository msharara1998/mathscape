"""The Mandelbrot set."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import ComplexArray
from mathscape.options import ComplexNumber, Number, WholeNumber, option
from mathscape.shapes.escape_time import EscapeTimeShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Mandelbrot(EscapeTimeShape):
    """The Mandelbrot set: z starts at one value, and the picture shows every c."""

    name = "mandelbrot"
    summary = "Mandelbrot set, the most famous fractal"
    default_theme = "frost"
    # The inside is large and flat, so it gets the calm background color.
    inside_value = 0.0

    # Shows the whole set, which is wider on the left than on the right.
    center: complex = option(-0.65 + 0j, "point in the middle of the picture", ComplexNumber())
    zoom: float = option(0.7, "how close to look; 2 is twice as close", Number(1e-3, 1e12))

    # Few iterations give the whole set a wide glow.
    iterations: int | None = option(
        50, "level of detail; use 500 or more when you zoom in", WholeNumber(1, 100_000)
    )
    z_start: complex = option(
        0j, "first value of z; other values than 0 bend and break the set", ComplexNumber(2.0)
    )

    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray]:
        """Start at one value and add the point. See the base class."""
        return np.full_like(points, self.z_start), points
