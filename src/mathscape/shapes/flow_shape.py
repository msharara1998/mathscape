"""Base class for the paths of points that move by a rule for their speed."""

from abc import abstractmethod
from dataclasses import dataclass
from typing import ClassVar

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.numeric import rotate
from mathscape.options import Number, WholeNumber, option
from mathscape.shapes.curve_shape import CurveShape


@dataclass(frozen=True, slots=True, kw_only=True)
class FlowShape(CurveShape):
    """Paths in space that follow three differential equations.

    Attributes:
        burn_in_steps: Steps thrown away at the start, so that only the
            attractor is drawn and not the path that leads to it.
        min_movement: Paths that move less than this have stopped at one point
            and would leave the picture empty.
        height_scale: Stretches z before the paths are viewed.
    """

    burn_in_steps: ClassVar[int] = 3000
    min_movement: ClassVar[float]
    height_scale: ClassVar[float] = 1.0

    lines: int = option(14, "number of lines", WholeNumber(1, 200))
    steps: int = option(3000, "length of each line", WholeNumber(100, 20_000))
    time_step: float = option(
        0.005, "time between two points of a line; smaller is more exact", Number(1e-4, 0.05)
    )
    turn: float = option(0.0, "walk around the shape, in degrees", Number())
    tilt: float = option(0.0, "look from the side (0) up to the top (90), in degrees", Number())

    @abstractmethod
    def start(self) -> FloatArray:
        """Choose where the lines start.

        Returns:
            Array of shape (3, lines) that holds x, y and z.
        """

    @abstractmethod
    def speed(self, state: FloatArray) -> FloatArray:
        """Evaluate the equations.

        Args:
            state: Array of shape (3, lines) that holds x, y and z.

        Returns:
            How fast x, y and z change, in the shape of ``state``.
        """

    def trace(self) -> tuple[FloatArray, FloatArray]:
        """Follow the paths and look at them from the chosen side. See the base class."""
        x, y, z = self.simulate()
        across, depth = rotate(x, y, self.turn)
        _, up = rotate(depth, z * self.height_scale, self.tilt)
        return across, up

    def simulate(self) -> FloatArray:
        """Follow all paths through space.

        Returns:
            Array of shape (3, lines, steps) that holds x, y and z.

        Raises:
            ValueError: If the paths fly off to infinity or stop moving.
        """
        state = self.start()
        history = np.empty((self.steps, *state.shape))

        # Overflow is reported once below instead of as a stream of warnings.
        with np.errstate(over="ignore", invalid="ignore"):
            for _ in range(self.burn_in_steps):
                state = self._advance(state)
            for step in range(self.steps):
                state = self._advance(state)
                history[step] = state

        if not np.isfinite(state).all():
            raise ValueError("the paths fly off to infinity; try values closer to the defaults")
        if np.ptp(history, axis=0).max() < self.min_movement:
            raise ValueError("the paths stop at a single point; try values closer to the defaults")
        return history.transpose(1, 2, 0)

    def _advance(self, state: FloatArray) -> FloatArray:
        """Move every path forward by one fourth-order Runge-Kutta step."""
        dt = self.time_step
        k1 = self.speed(state)
        k2 = self.speed(state + 0.5 * dt * k1)
        k3 = self.speed(state + 0.5 * dt * k2)
        k4 = self.speed(state + dt * k3)
        return state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
