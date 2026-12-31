"""The Lorenz attractor."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, option
from mathscape.shapes.flow_shape import FlowShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Lorenz(FlowShape):
    """The Lorenz attractor, a simple model of warm air that rises and turns."""

    name = "lorenz"
    summary = "Lorenz attractor, the butterfly of chaos theory"
    # The standard attractor is about 40 units wide.
    min_movement = 1.0
    # Slightly flattens the butterfly.
    height_scale = 0.98
    # A few very wide loops would shrink the butterfly.
    trim_outliers = True
    show_axis = True
    glow_positions = ((4, 0.43), (7, 0.72))

    rotation: float = option(20.0, "counter-clockwise rotation in degrees", Number())
    sigma: float = option(10.0, "how easily movement spreads in the air", Number(low=1e-6))
    rho: float = option(28.0, "heating; it changes the shape the most", Number(low=1e-6))
    beta: float = option(8.0 / 3.0, "form of the air roll", Number(low=1e-6))

    def start(self) -> FloatArray:
        """Start the lines close to each other. See the base class."""
        index = np.arange(1, self.lines + 1)
        # Divide by whole numbers instead of adding up 0.1 and 0.05. That gives the
        # closest float to each decimal value, and in a chaotic system even the last
        # digit of the start changes the final picture.
        return np.array([index / 10, np.ones(self.lines), (20 + index) / 20])

    def speed(self, state: FloatArray) -> FloatArray:
        """Evaluate the Lorenz equations. See the base class."""
        x, y, z = state
        return np.array([self.sigma * (y - x), x * (self.rho - z) - y, x * y - self.beta * z])
