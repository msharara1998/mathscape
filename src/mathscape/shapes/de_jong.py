"""De Jong attractors."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, option
from mathscape.shapes.point_shape import PointShape


@dataclass(frozen=True, slots=True, kw_only=True)
class DeJong(PointShape):
    """A De Jong attractor: four waves of equal strength bend the plane into ribbons."""

    name = "dejong"
    summary = "De Jong attractor, thin ribbons made of millions of points"
    default_theme = "neon"

    a: float = option(-2.0, "speed of the sine wave that gives the new x", Number(-10, 10))
    b: float = option(-2.0, "speed of the cosine wave that gives the new x", Number(-10, 10))
    c: float = option(-1.2, "speed of the sine wave that gives the new y", Number(-10, 10))
    d: float = option(2.0, "speed of the cosine wave that gives the new y", Number(-10, 10))

    def jump(
        self, x: FloatArray, y: FloatArray, _random: np.random.Generator, /
    ) -> tuple[FloatArray, FloatArray]:
        """Apply the De Jong formula. See the base class."""
        return (
            np.sin(self.a * y) - np.cos(self.b * x),
            np.sin(self.c * x) - np.cos(self.d * y),
        )
