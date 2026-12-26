"""The Mandelbrot set."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import ComplexArray
from mathscape.options import complex_number, number, option, whole_number
from mathscape.shapes.escape_time import EscapeTimeShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Mandelbrot(EscapeTimeShape):
    """The Mandelbrot set: z starts at 0, and the picture shows every c."""

    name = "mandelbrot"
    summary = "Mandelbrot set, the most famous fractal"
    default_theme = "frost"
    # The inside is large and flat, so it gets the calm background color.
    inside_value = 0.0

    # Shows the whole set, which is wider on the left than on the right.
    center: complex = option(-0.65 + 0j, "point in the middle of the picture", complex_number())
    zoom: float = option(0.7, "how close to look; 2 is twice as close", number(1e-3, 1e12))

    # Few iterations give the whole set a wide glow.
    iterations: int | None = option(
        50, "level of detail; use 500 or more when you zoom in", whole_number(1, 100_000)
    )

    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray]:
        """Start at 0 and add the point. See the base class."""
        return np.zeros_like(points), points
