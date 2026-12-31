"""Base class for shapes that appear when millions of points jump around."""

from abc import abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, FloatArray
from mathscape.numeric import rotate
from mathscape.options import Number, WholeNumber, option
from mathscape.painters import paint_density
from mathscape.shapes.base import Shape
from mathscape.themes import Theme

# This many points move at the same time. Small groups fit in the CPU cache.
GROUP_SIZE = 50_000
# Jumps thrown away at the start, before the points have settled on the shape.
BURN_IN_JUMPS = 50
# Jumps collected before they are painted.
BATCH_JUMPS = 20

MILLION = 1_000_000

# With many settings, all points end up on a few single spots. To find out, some
# points jump until they settle. Then the squares of a fine grid that they touch
# are counted.
TEST_POINTS = 1000
TEST_JUMPS = 500
SQUARES_PER_SIDE = 400
FEWEST_SQUARES = 50


@dataclass(frozen=True, slots=True, kw_only=True)
class PointShape(Shape):
    """A shape made by a rule that moves points from place to place."""

    points: int = option(40, "millions of points; more gives less grain", WholeNumber(1, 1000))
    rotation: float = option(0.0, "counter-clockwise rotation in degrees", Number())

    @abstractmethod
    def jump(
        self, x: FloatArray, y: FloatArray, random: np.random.Generator, /
    ) -> tuple[FloatArray, FloatArray]:
        """Move every point once.

        Args:
            x: Horizontal positions.
            y: Vertical positions.
            random: Source of random numbers, for rules that use chance.

        Returns:
            The new horizontal and vertical positions.
        """

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the shape with the density painter. See the base class."""
        if self._count_squares() < FEWEST_SQUARES:
            raise ValueError("these values give only a few dots; try values further from 0")
        batches = (rotate(x, y, self.rotation) for x, y in self.batches())
        return paint_density(batches, canvas, theme.gradient)

    def batches(self) -> Iterator[tuple[FloatArray, FloatArray]]:
        """Move the points around and collect where they land.

        Yields:
            The x and y positions of one million points.
        """
        # A fixed seed gives the same picture every time.
        random = np.random.default_rng(seed=0)
        x, y = random.uniform(-1, 1, (2, GROUP_SIZE))
        for _ in range(BURN_IN_JUMPS):
            x, y = self.jump(x, y, random)

        batch_x = np.empty((BATCH_JUMPS, GROUP_SIZE))
        batch_y = np.empty((BATCH_JUMPS, GROUP_SIZE))
        for _ in range(self.points * MILLION // batch_x.size):
            for index in range(BATCH_JUMPS):
                x, y = self.jump(x, y, random)
                batch_x[index], batch_y[index] = x, y
            yield batch_x.ravel(), batch_y.ravel()

    def _count_squares(self) -> int:
        """Count the small squares that some points touch after many jumps."""
        random = np.random.default_rng(seed=0)
        x, y = random.uniform(-1, 1, (2, TEST_POINTS))
        for _ in range(TEST_JUMPS):
            x, y = self.jump(x, y, random)
        # The limit keeps points that almost share one spot in one square.
        square_size = max(np.ptp(x), np.ptp(y), 1e-3) / SQUARES_PER_SIDE
        squares = np.floor(np.array([x, y]) / square_size)
        return np.unique(squares, axis=1).shape[1]
