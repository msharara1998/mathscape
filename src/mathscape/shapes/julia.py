"""Julia sets."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import ComplexArray
from mathscape.options import ComplexNumber, option
from mathscape.shapes.escape_time import EscapeTimeShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Julia(EscapeTimeShape):
    """A Julia set: c is fixed, and the picture shows every starting z."""

    name = "julia"
    summary = "Julia set, a fractal with endless spirals"
    default_theme = "viridis"
    inside_value = 1.0

    # Further than 2 from 0, every Julia set is scattered dust that is too thin to see.
    c: complex = option(-0.79 + 0.15j, "number that decides the shape", ComplexNumber(2.0))

    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray]:
        """Start at the point itself. See the base class."""
        return points, np.full_like(points, self.c)
