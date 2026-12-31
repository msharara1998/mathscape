"""The Newton fractal."""

import math
from dataclasses import dataclass

import numpy as np

from mathscape.canvas import ComplexArray, FloatArray
from mathscape.numeric import whole_power
from mathscape.options import ComplexNumber, WholeNumber, option
from mathscape.shapes.field_shape import FieldShape

# A point has settled when its last step was shorter than this.
SETTLED = 1e-6

MAX_ITERATIONS = 100_000


@dataclass(frozen=True, slots=True, kw_only=True)
class Newton(FieldShape):
    """Newton's method for z^power = 1: each point walks to one of the solutions.

    The formula is z -> z - relaxation * (z^power - 1) / (power * z^(power-1)) + offset.
    """

    name = "newton"
    summary = "Newton fractal, glowing chains between the solutions of an equation"
    default_theme = "aurora"

    iterations: int | None = option(
        40,
        "largest number of steps; use more if the picture is too bright, fewer if it is too dark",
        WholeNumber(10, MAX_ITERATIONS),
    )
    power: int = option(
        3, "power of z in the equation; it sets the number of arms", WholeNumber(3, 12)
    )
    relaxation: complex = option(
        1 + 0j,
        "length of each step; 1 is the normal method, 1.5 makes the chains wider, and a second"
        " part such as 1+0.5j bends them into spirals",
        ComplexNumber(2.0),
    )
    offset: complex = option(
        0j,
        "number added after each step; 0 is the normal method, and other values such as 0.3"
        " open the chains and stretch the pattern to one side",
        ComplexNumber(1.0),
    )

    def values_at(self, points: ComplexArray, iterations: int, *, smooth: bool) -> FloatArray:
        """Count the steps until each point stops moving. See the base class."""
        self._check_points_settle(iterations)
        z = points.ravel()
        # Points that never settle count as the slowest ones.
        values = np.full(points.size, float(iterations))
        # Only points that still move are repeated.
        active = np.arange(points.size)
        previous = np.ones(points.size)

        for iteration in range(1, iterations + 1):
            # At 0 the curve is flat and the step is infinite: such a point never settles.
            with np.errstate(all="ignore"):
                step = self.offset - self.relaxation / self.power * (
                    z - 1 / whole_power(z, self.power - 1)
                )
                distance = np.abs(step)
            settled = distance < SETTLED
            if settled.any():
                values[active[settled]] = iteration
                if smooth:
                    values[active[settled]] -= _overshoot(previous[settled], distance[settled])
            moving = np.isfinite(distance) & ~settled
            active, z, previous = active[moving], (z + step)[moving], distance[moving]
            if active.size == 0:
                break

        return np.clip(values / iterations, 0.0, 1.0).reshape(points.shape)

    def _check_points_settle(self, iterations: int) -> None:
        """Refuse settings that give an empty picture.

        Near a solution, each step multiplies the distance to it by a fixed
        factor. The points can only settle if this factor is below 1.

        Args:
            iterations: Largest number of steps.

        Raises:
            ValueError: If the points do not settle, or need more steps.
        """
        factor = 1.0
        # With almost no step length, the points only drift.
        if abs(self.relaxation) > 0.01:
            # With an offset, the points settle a little beside the solutions of the equation.
            polynomial = np.zeros(self.power + 1, dtype=np.complex128)
            polynomial[0] = 1
            polynomial[1] = -self.power * self.offset / self.relaxation
            polynomial[-1] = -1
            z = np.roots(polynomial)
            slopes = 1 - self.relaxation / self.power * (1 + (self.power - 1) / z**self.power)
            factor = float(np.abs(slopes).min())

        if factor >= SETTLED ** (1 / MAX_ITERATIONS):
            raise ValueError(
                "the points never settle; use a relaxation closer to 1 or an offset closer to 0"
            )
        needed = math.ceil(math.log(SETTLED) / math.log(max(factor, SETTLED)))
        if needed > iterations:
            raise ValueError(f"the points settle too slowly; use at least {needed} iterations")


def _overshoot(before: FloatArray, after: FloatArray) -> FloatArray:
    """Find how much of the last step was not needed to settle.

    Newton's method doubles the number of correct digits in each step, so the
    logarithm of the number of digits grows evenly.

    Args:
        before: Length of the second to last step of each point.
        after: Length of the last step, below ``SETTLED``.

    Returns:
        Values from 0 to 1, where 1 means that the whole step was not needed.
    """
    # The limits keep the logarithms finite for very long and very short steps.
    digits_before = -np.log(np.clip(before, SETTLED, 0.5))
    digits_after = -np.log(np.maximum(after, 1e-30))
    return np.log(digits_after / -math.log(SETTLED)) / np.log(digits_after / digits_before)
