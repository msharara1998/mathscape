"""Clifford attractors."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, option
from mathscape.shapes.point_shape import PointShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Clifford(PointShape):
    """A Clifford attractor: sine and cosine waves fold the plane into soft sheets."""

    name = "clifford"
    summary = "Clifford attractor, soft folds made of millions of points"
    default_theme = "ember"

    a: float = option(-1.4, "speed of the waves that give the new x", Number(-10, 10))
    b: float = option(1.6, "speed of the waves that give the new y", Number(-10, 10))
    c: float = option(1.0, "strength of the cosine wave in x", Number(-10, 10))
    d: float = option(0.7, "strength of the cosine wave in y", Number(-10, 10))

    def jump(
        self, x: FloatArray, y: FloatArray, _random: np.random.Generator, /
    ) -> tuple[FloatArray, FloatArray]:
        """Apply the Clifford formula. See the base class."""
        return (
            np.sin(self.a * y) + self.c * np.cos(self.a * x),
            np.sin(self.b * x) + self.d * np.cos(self.b * y),
        )
