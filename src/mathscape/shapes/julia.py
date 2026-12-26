"""Julia sets."""

from dataclasses import dataclass

from mathscape.canvas import ComplexArray
from mathscape.options import complex_number, option
from mathscape.shapes.escape_time import EscapeTimeShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Julia(EscapeTimeShape):
    """A Julia set: c is fixed, and the picture shows every starting z."""

    name = "julia"
    summary = "Julia set, a fractal with endless spirals"
    default_theme = "viridis"
    inside_value = 1.0

    # Further than 2 from 0, every Julia set is scattered dust that is too thin to see.
    c: complex = option(-0.79 + 0.15j, "number that decides the shape", complex_number(2.0))

    def start(self, points: ComplexArray) -> tuple[ComplexArray, complex]:
        """Start at the point itself. See the base class."""
        return points, self.c
