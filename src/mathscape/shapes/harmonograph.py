"""Harmonograph drawings."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, WholeNumber, option
from mathscape.shapes.curve_shape import CurveShape

# Enough for smooth curves in a 4k picture.
POINTS_PER_SWING = 200
# Only very dense drawings reach this limit, and there the corners cannot be seen.
MAX_POINTS = 50_000
# The pen stops when its swings have shrunk to e^-4, about 2 %. After that, it would
# only make a dot in the center.
MAX_SHRINKING = 4.0
# Drawings that are narrower than this share of their length look like a straight line.
MIN_WIDTH = 0.03


@dataclass(frozen=True, slots=True, kw_only=True)
class Harmonograph(CurveShape):
    """The path of a pen that is moved by four pendulums, two for each direction."""

    name = "harmonograph"
    summary = "Harmonograph, a pen on slowly fading pendulums"
    default_theme = "moonlight"
    keep_proportions = True

    speed_a: float = option(
        2.0, "speed of the first pendulum; small whole numbers give calm forms", Number(0.5, 8)
    )
    speed_b: float = option(
        3.0, "speed of the second pendulum; its ratio to speed a decides the form", Number(0.5, 8)
    )
    detune: float = option(
        0.001,
        "small difference from the exact speeds; more makes the form drift and change",
        Number(-0.1, 0.1),
    )
    second_swing: float = option(
        1.0, "strength of the second swing in each direction; 0 gives a simple form", Number(0, 3)
    )
    start_angle: float = option(
        0.0, "start angle of the first swings in degrees; it changes the form", Number(-360, 360)
    )
    decay: float = option(
        0.0075, "loss of energy; more pulls the lines to the center faster", Number(0, 0.1)
    )
    turns: float = option(32.0, "drawing time; more gives more lines", Number(2, 60))
    stretch: float = option(
        1.7, "width of the swings; use less than 1 for a phone screen", Number(0.2, 5)
    )
    lines: int = option(2, "number of lines", WholeNumber(1, 12))
    line_gap: float = option(
        4.6, "difference in start angle between the lines, in degrees", Number(0, 90)
    )

    def trace(self) -> tuple[FloatArray, FloatArray]:
        """Add two fading swings for each direction. See the base class."""
        time = self._time()
        start = np.radians(self.start_angle + self.line_gap * np.arange(self.lines))[:, np.newaxis]

        def swing(speed: float, angle: FloatArray | float, loss: float) -> FloatArray:
            """Calculate one fading swing. The loss is relative to the decay setting."""
            return np.sin(speed * time + angle) * np.exp(-self.decay * loss * time)

        # Real pendulums are never equal, so each one loses energy at its own rate.
        x = swing(self.speed_a, start, 16 / 15) + self.second_swing * swing(
            self.speed_b + self.detune, 1.5, 12 / 15
        )
        y = swing(self.speed_b, start, 14 / 15) + self.second_swing * swing(
            self.speed_a + 2 * self.detune, 0.5, 18 / 15
        )
        narrow, wide = np.linalg.eigvalsh(np.cov(x.ravel(), y.ravel()))
        if narrow < MIN_WIDTH**2 * wide:
            raise ValueError("these swings only make a straight line; try two different speeds")
        return self.stretch * x, y

    def _time(self) -> FloatArray:
        """Return the moments to calculate, from the start until the pen stops."""
        end = 2 * np.pi * self.turns
        if self.decay * end > MAX_SHRINKING:
            end = MAX_SHRINKING / self.decay
        swings = max(self.speed_a, self.speed_b) * end / (2 * np.pi)
        return np.linspace(0, end, min(int(POINTS_PER_SWING * swings) + 2, MAX_POINTS))
