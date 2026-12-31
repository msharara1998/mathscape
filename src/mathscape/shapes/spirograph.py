"""Spirograph patterns."""

import math
from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Choice, Number, WholeNumber, option
from mathscape.shapes.curve_shape import CurveShape

# Enough for smooth circles in a 4k picture.
POINTS_PER_CIRCLE = 200
# Only very dense patterns reach this limit, and there the corners cannot be seen.
MAX_POINTS = 100_000


@dataclass(frozen=True, slots=True, kw_only=True)
class Spirograph(CurveShape):
    """The path of pens in a small wheel that rolls along a ring."""

    name = "spirograph"
    summary = "Spirograph, the pattern of a rolling toy wheel"
    default_theme = "neon"
    keep_proportions = True

    ring: int = option(
        96,
        "teeth on the ring; without a common divisor with the wheel, the pattern is rich",
        WholeNumber(10, 500),
    )
    wheel: int = option(
        35, "teeth on the wheel; inside the ring, it must be smaller", WholeNumber(3, 499)
    )
    side: str = option(
        "inside", "side of the ring where the wheel rolls", Choice(("inside", "outside"))
    )
    pen: float = option(
        0.8,
        "distance of the first pen from the wheel center; 1 is the edge, more gives larger loops",
        Number(0.1, 3),
    )
    pens: int = option(2, "number of pens, each draws one line", WholeNumber(1, 12))
    pen_gap: float = option(
        0.24, "distance between the pens, toward the wheel center and past it", Number(0, 1)
    )
    twist: float = option(
        0.0, "degrees that the line of each next pen is turned", Number(-360, 360)
    )

    def trace(self) -> tuple[FloatArray, FloatArray]:
        """Roll the wheel until the pattern closes. See the base class."""
        if self.side == "inside" and self.wheel >= self.ring:
            raise ValueError(
                "the wheel must be smaller than the ring, or roll on the outside of the ring"
            )
        # A negative wheel size turns the formula for the inside into the one for the outside.
        wheel = self.wheel if self.side == "inside" else -self.wheel
        distance = self.ring - wheel
        divisor = math.gcd(self.ring, self.wheel)
        # The pattern closes when both the wheel and the ring have made full turns.
        ring_turns = self.wheel // divisor
        wheel_turns = distance // divisor

        points = min(POINTS_PER_CIRCLE * max(ring_turns, wheel_turns), MAX_POINTS)
        turn = np.linspace(0, 2 * np.pi, points + 1)
        pen_number = np.arange(self.pens)[:, np.newaxis]
        pen_distance = wheel * (self.pen - self.pen_gap * pen_number)
        twist = np.radians(self.twist) * pen_number
        ring_angle = ring_turns * turn + twist
        # The sign keeps the wheel turning against its path inside and with it outside.
        wheel_angle = math.copysign(wheel_turns, wheel) * turn - twist
        return (
            distance * np.cos(ring_angle) + pen_distance * np.cos(wheel_angle),
            distance * np.sin(ring_angle) - pen_distance * np.sin(wheel_angle),
        )
