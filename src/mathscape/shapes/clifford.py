"""Clifford attractors."""

from collections.abc import Iterator
from dataclasses import dataclass

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas, FloatArray
from mathscape.options import number, option, whole_number
from mathscape.painters import paint_density
from mathscape.shapes.base import Shape
from mathscape.themes import Theme

# This many points move at the same time. Small groups fit in the CPU cache.
GROUP_SIZE = 50_000
# Moves thrown away at the start, before the points have settled on the shape.
BURN_IN_MOVES = 50
# Moves collected before they are painted.
BATCH_MOVES = 20

MILLION = 1_000_000


@dataclass(frozen=True, slots=True, kw_only=True)
class Clifford(Shape):
    """A Clifford attractor: points that jump around and slowly reveal a shape."""

    name = "clifford"
    summary = "Clifford attractor, soft folds made of millions of points"
    default_theme = "ember"

    a: float = option(-1.4, "first number in the formula", number(-10, 10))
    b: float = option(1.6, "second number in the formula", number(-10, 10))
    c: float = option(1.0, "third number in the formula", number(-10, 10))
    d: float = option(0.7, "fourth number in the formula", number(-10, 10))
    points: int = option(40, "millions of points; more gives less grain", whole_number(1, 1000))

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the attractor. See the base class."""
        return paint_density(self.batches(), canvas, theme.gradient)

    def batches(self) -> Iterator[tuple[FloatArray, FloatArray]]:
        """Move the points around and collect where they land.

        Yields:
            The x and y positions of one million points.
        """
        # A fixed seed gives the same picture every time.
        x, y = np.random.default_rng(seed=0).uniform(-1, 1, (2, GROUP_SIZE))
        for _ in range(BURN_IN_MOVES):
            x, y = self._move(x, y)

        batch_x = np.empty((BATCH_MOVES, GROUP_SIZE))
        batch_y = np.empty((BATCH_MOVES, GROUP_SIZE))
        for _ in range(self.points * MILLION // batch_x.size):
            for move in range(BATCH_MOVES):
                x, y = self._move(x, y)
                batch_x[move], batch_y[move] = x, y
            yield batch_x.ravel(), batch_y.ravel()

    def _move(self, x: FloatArray, y: FloatArray) -> tuple[FloatArray, FloatArray]:
        """Move every point once."""
        return (
            np.sin(self.a * y) + self.c * np.cos(self.a * x),
            np.sin(self.b * x) + self.d * np.cos(self.b * y),
        )
