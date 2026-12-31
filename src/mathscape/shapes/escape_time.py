"""Base class for fractals that ask how fast each point flies away."""

from abc import abstractmethod
from dataclasses import dataclass
from typing import ClassVar

import numpy as np

from mathscape.canvas import ComplexArray, FloatArray
from mathscape.numeric import whole_power
from mathscape.options import WholeNumber, option
from mathscape.shapes.field_shape import FieldShape

# Far larger than the 2.0 needed to detect escape: the extra iterations make
# the smooth coloring free of visible bands.
BAILOUT = 256.0


@dataclass(frozen=True, slots=True, kw_only=True)
class EscapeTimeShape(FieldShape):
    """A fractal made by repeating z -> z^power + c.

    Attributes:
        inside_value: Value from 0 to 1 for points that never fly away.
    """

    inside_value: ClassVar[float]

    power: int = option(
        2, "power of z in the formula; it sets the number of arms", WholeNumber(2, 12)
    )

    @abstractmethod
    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray]:
        """Choose the first z and the c for each point of the picture.

        Args:
            points: Points of the plane.

        Returns:
            The first z and the c, both in the shape of ``points``.
        """

    def fold(self, z: ComplexArray) -> ComplexArray:
        """Change z before each step. By default, z stays as it is.

        Args:
            z: Values of the points that have not escaped yet.

        Returns:
            The changed values, in the shape of ``z``.
        """
        return z

    def values_at(self, points: ComplexArray, iterations: int, *, smooth: bool) -> FloatArray:
        """Measure how long each point stays close. See the base class."""
        z, c = (array.ravel() for array in self.start(points))
        values = np.full(points.size, self.inside_value * iterations)
        # Only points that have not escaped yet are repeated.
        active = np.arange(points.size)

        for iteration in range(1, iterations + 1):
            z = whole_power(self.fold(z), self.power) + c
            distance = np.abs(z)
            escaped = distance > BAILOUT
            if not escaped.any():
                continue

            if smooth:
                overshoot = np.log2(np.log(distance[escaped])) / np.log2(self.power)
                values[active[escaped]] = iteration - overshoot
            else:
                values[active[escaped]] = iteration
            active, z, c = active[~escaped], z[~escaped], c[~escaped]
            if active.size == 0:
                break

        return np.clip(values / iterations, 0.0, 1.0).reshape(points.shape)
