"""The Rössler attractor."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, WholeNumber, option
from mathscape.shapes.flow_shape import FlowShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Rossler(FlowShape):
    """The Rössler attractor, a flat spiral that rises and folds back into itself."""

    name = "rossler"
    summary = "Rössler attractor, a flat spiral with one fold"
    default_theme = "frost"
    # The standard attractor is about 20 units wide.
    min_movement = 0.5
    # With a small a, the spiral needs a long time to grow to its full size.
    burn_in_steps = 10_000

    lines: int = option(8, "number of lines", WholeNumber(1, 200))
    steps: int = option(8000, "length of each line", WholeNumber(100, 20_000))
    time_step: float = option(
        0.01, "time between two points of a line; smaller is more exact", Number(1e-4, 0.05)
    )
    tilt: float = option(65.0, "look from the side (0) up to the top (90), in degrees", Number())
    a: float = option(
        0.2,
        "how fast the spiral grows; 0.1 gives a single ring, 0.35 wild, high loops",
        Number(0.05, 0.4),
    )
    b: float = option(
        0.2,
        "calms the path; 1 or more leaves only a few flat rings, near 0 the fold is high",
        Number(0.01, 5),
    )
    c: float = option(
        5.7,
        "how far the spiral grows before it folds; 3 gives two rings, 4 four, 5 or more chaos",
        Number(1, 30),
    )

    def start(self) -> FloatArray:
        """Start the lines close to each other. See the base class."""
        return np.ones((3, self.lines)) + 0.01 * np.arange(self.lines)

    def speed(self, state: FloatArray) -> FloatArray:
        """Evaluate the Rössler equations. See the base class."""
        x, y, z = state
        return np.array([-y - z, x + self.a * y, self.b + z * (x - self.c)])
