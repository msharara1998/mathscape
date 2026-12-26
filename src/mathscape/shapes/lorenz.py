"""The Lorenz attractor."""

from dataclasses import dataclass

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, FloatArray
from mathscape.options import number, option, whole_number
from mathscape.painters import paint_curves
from mathscape.shapes.base import Shape
from mathscape.themes import Theme

TIME_STEP = 0.005
# Steps thrown away at the start, so that only the attractor itself is drawn
# and not the path that leads to it.
BURN_IN_STEPS = 3000

# The standard attractor is about 40 units wide. Paths that move less than this
# have stopped at a fixed point and would leave the picture empty.
MIN_MOVEMENT = 1.0

# Slightly flattens the butterfly.
Z_STRETCH = 0.98

# Line number and position along that line of the two glowing points.
GLOW_POSITIONS = ((4, 0.43), (7, 0.72))


@dataclass(frozen=True, slots=True, kw_only=True)
class Lorenz(Shape):
    """The Lorenz attractor, seen from the side."""

    name = "lorenz"
    summary = "Lorenz attractor, the butterfly of chaos theory"

    rotation: float = option(20.0, "counter-clockwise rotation in degrees", number())
    lines: int = option(14, "number of lines", whole_number(1, 200))
    steps: int = option(3000, "length of each line", whole_number(100, 20_000))
    sigma: float = option(10.0, "first number in the equations", number(low=1e-6))
    rho: float = option(28.0, "second number; it changes the shape the most", number(low=1e-6))
    beta: float = option(8.0 / 3.0, "third number in the equations", number(low=1e-6))

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the attractor. See the base class."""
        paths = self.simulate()
        return paint_curves(
            paths[..., 0],
            paths[..., 2] * Z_STRETCH,
            canvas,
            theme.line_colors,
            rotation=self.rotation,
            show_axis=True,
            glow_positions=GLOW_POSITIONS,
        )

    def simulate(self) -> FloatArray:
        """Follow several paths that start very close to each other.

        Returns:
            Array of shape (lines, steps, 3) that holds x, y and z.

        Raises:
            ValueError: If the paths fly off to infinity or stop moving.
        """
        state = _initial_state(self.lines)
        history = np.empty((self.steps, 3, self.lines))

        # Overflow is reported once below instead of as a stream of warnings.
        with np.errstate(over="ignore", invalid="ignore"):
            for _ in range(BURN_IN_STEPS):
                state = self._advance(state)
            for step in range(self.steps):
                state = self._advance(state)
                history[step] = state

        if not np.isfinite(state).all():
            raise ValueError("the paths fly off to infinity; use smaller sigma, rho or beta values")
        if np.ptp(history, axis=0).max() < MIN_MOVEMENT:
            raise ValueError("the paths stop at a single point; try a rho value of 25 or more")
        return history.transpose(2, 0, 1)

    def _advance(self, state: FloatArray) -> FloatArray:
        """Move every path forward by one fourth-order Runge-Kutta step."""
        dt = TIME_STEP
        k1 = self._derivatives(state)
        k2 = self._derivatives(state + 0.5 * dt * k1)
        k3 = self._derivatives(state + 0.5 * dt * k2)
        k4 = self._derivatives(state + dt * k3)
        return state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)

    def _derivatives(self, state: FloatArray) -> FloatArray:
        """Evaluate the Lorenz equations for every column of the state."""
        x, y, z = state
        return np.array([self.sigma * (y - x), x * (self.rho - z) - y, x * y - self.beta * z])


def _initial_state(lines: int) -> FloatArray:
    """Return evenly spaced starting points, one per column."""
    index = np.arange(1, lines + 1)
    # Divide by whole numbers instead of adding up 0.1 and 0.05. That gives the
    # closest float to each decimal value, and in a chaotic system even the last
    # digit of the start changes the final picture.
    return np.array([index / 10, np.ones(lines), (20 + index) / 20])
