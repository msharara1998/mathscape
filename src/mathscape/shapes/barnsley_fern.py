"""The Barnsley fern."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.numeric import rotate
from mathscape.options import Number, option
from mathscape.shapes.point_shape import PointShape

# How many of 100 jumps use each rule: stem, smaller copy, left leaf, right leaf.
JUMPS_PER_HUNDRED = (1, 85, 7, 7)

# The part of each leaf rule that shrinks, turns and flips the plant: a, b, c, d.
LEFT_LEAF = np.array([[0.2, -0.26], [0.23, 0.22]])
RIGHT_LEAF = np.array([[-0.15, 0.28], [0.26, 0.24]])

# How far the smaller copy and the left leaf move up.
STEP = 1.6
# The plant in Barnsley's table, and how much its stem rule shrinks the height.
USUAL_GROWTH = 0.85
USUAL_BEND = 0.04
USUAL_STEM = 0.16


@dataclass(frozen=True, slots=True, kw_only=True)
class BarnsleyFern(PointShape):
    """The Barnsley fern: four rules, chosen by chance, build a plant from its own copies."""

    name = "fern"
    summary = "Barnsley fern, a plant made of smaller copies of itself"
    default_theme = "aurora"

    # On a wide picture, the fern has more room when it leans to the side.
    rotation: float = option(
        -65.0, "counter-clockwise rotation in degrees; 0 stands upright", Number()
    )
    # The ranges keep every rule a contraction: it always moves two points closer
    # together, so the points can never fly away.
    growth: float = option(
        USUAL_GROWTH,
        "size of each part of the plant compared to the one below; more gives more leaves",
        Number(0.78, 0.92),
    )
    bend: float = option(
        USUAL_BEND,
        "bend of the stem; 0 is straight, 0.3 is a spiral, below 0 bends the other way",
        Number(-0.3, 0.3),
    )
    leaf_size: float = option(1.0, "size of the leaves; 1.5 is one and a half", Number(0.6, 1.5))
    leaf_angle: float = option(
        0.0,
        "degrees that the leaves turn towards the tip; below 0 they spread out",
        Number(-60, 60),
    )
    right_leaf_height: float = option(
        0.44, "where the right leaves start; at 1.6 the leaves sit in pairs", Number(0, 1.6)
    )

    def jump(
        self, x: FloatArray, y: FloatArray, random: np.random.Generator, /
    ) -> tuple[FloatArray, FloatArray]:
        """Move every point with a rule chosen by chance. See the base class."""
        # One column per jump out of 100, so a random column is also a random rule.
        columns = np.repeat(self.rules(), JUMPS_PER_HUNDRED, axis=0).T
        chosen = random.integers(columns.shape[1], size=x.size)
        a, b, c, d, f = (row[chosen] for row in columns)
        return a * x + b * y, c * x + d * y + f

    def rules(self) -> FloatArray:
        """List the four rules of the fern.

        Returns:
            One row per rule: stem, smaller copy, left leaf and right leaf. The
            columns a, b, c, d and f mean: new x = a*x + b*y, new y = c*x + d*y + f.
        """
        # The stem has to end where the smaller copy starts. A taller plant needs a
        # stem rule that shrinks more.
        height_ratio = _height(USUAL_GROWTH, USUAL_BEND) / _height(self.growth, self.bend)
        stem = USUAL_STEM * height_ratio
        left = self._leaf(LEFT_LEAF, -self.leaf_angle)
        right = self._leaf(RIGHT_LEAF, self.leaf_angle)
        return np.array(
            [
                [0, 0, 0, stem, 0],
                [self.growth, self.bend, -self.bend, self.growth, STEP],
                [*left, STEP],
                [*right, self.right_leaf_height],
            ]
        )

    def _leaf(self, matrix: FloatArray, degrees: float) -> FloatArray:
        """Resize a leaf and turn it around the point where it meets the stem."""
        x, y = rotate(*matrix, degrees)
        return self.leaf_size * np.concatenate([x, y])


def _height(growth: float, bend: float) -> float:
    """Find the height of the main stem by following the smaller copies upwards."""
    x = y = highest = 0.0
    for _ in range(100):
        x, y = growth * x + bend * y, growth * y - bend * x + STEP
        highest = max(highest, y)
    return highest
