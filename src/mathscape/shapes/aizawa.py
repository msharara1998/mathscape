"""The Aizawa attractor."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, WholeNumber, option
from mathscape.shapes.flow_shape import FlowShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Aizawa(FlowShape):
    """The Aizawa attractor, a ball with a tube through its center."""

    name = "aizawa"
    summary = "Aizawa attractor, a ball with a tube through its center"
    default_theme = "aurora"
    # The standard attractor is about 3 units wide.
    min_movement = 0.1

    lines: int = option(8, "number of lines", WholeNumber(1, 200))
    steps: int = option(6000, "length of each line", WholeNumber(100, 20_000))
    time_step: float = option(
        0.01, "time between two points of a line; smaller is more exact", Number(1e-4, 0.05)
    )
    a: float = option(
        0.95,
        "height of the ball; 1 is tall, below 0.7 it sinks to a ring, "
        "from about 1.1 the paths can stop",
        Number(0, 1.5),
    )
    b: float = option(
        0.7,
        "height where the circles start to grow; 0.6 gives a thin tube, 1 or more a ring, "
        "below about 0.6 the paths can stop",
        Number(0, 2),
    )
    c: float = option(
        0.6,
        "upward push; more makes the tube in the center wider, below about 0.5 the paths can stop",
        Number(0, 5),
    )
    d: float = option(
        3.5,
        "how fast the paths turn; 1 gives a few large loops, 12 a dense, even net",
        Number(0, 30),
    )
    e: float = option(
        0.25,
        "how much the top is pressed down; 0.1 gives a tall ball, 1 or more a ring",
        Number(0, 3),
    )
    f: float = option(
        0.1,
        "how uneven the ball is; 0 is perfectly round, 0.5 is wild with a very thin tube",
        Number(-1, 1),
    )

    def start(self) -> FloatArray:
        """Start the lines close to each other. See the base class."""
        return np.array([[0.1], [0.0], [0.0]]) + 0.01 * np.arange(self.lines)

    def speed(self, state: FloatArray) -> FloatArray:
        """Evaluate the Aizawa equations. See the base class."""
        x, y, z = state
        growth = z - self.b
        radius_squared = x * x + y * y
        return np.array(
            [
                growth * x - self.d * y,
                self.d * x + growth * y,
                self.c
                + self.a * z
                - z**3 / 3
                - radius_squared * (1 + self.e * z)
                + self.f * z * x**3,
            ]
        )
