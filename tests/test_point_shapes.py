"""The De Jong attractor and the Barnsley fern follow their mathematics."""

from itertools import product

import numpy as np
import pytest

from mathscape.canvas import Canvas
from mathscape.shapes.barnsley_fern import BarnsleyFern
from mathscape.shapes.clifford import Clifford
from mathscape.shapes.de_jong import DeJong
from mathscape.themes import THEMES

CANVAS = Canvas(160, 90)


def test_de_jong_follows_the_known_path() -> None:
    """The first jumps from (0, 0) match the values that were worked out by hand."""
    random = np.random.default_rng(seed=0)
    x, y = np.zeros(1), np.zeros(1)
    path = []
    for _ in range(3):
        x, y = DeJong().jump(x, y, random)
        path.append((x[0], y[0]))
    np.testing.assert_allclose(path, [(-1, -1), (1.325, 1.348), (0.451, -0.097)], atol=1e-3)


@pytest.mark.parametrize("shape_type", [Clifford, DeJong])
@pytest.mark.parametrize("value", [0.0, 0.1, 1.0])
def test_values_that_give_only_dots_are_refused(
    shape_type: type[Clifford | DeJong], value: float
) -> None:
    """The user gets advice instead of an empty picture."""
    shape = shape_type(points=1, a=value, b=value, c=value, d=value)
    with pytest.raises(ValueError, match="only a few dots"):
        shape.render(CANVAS, THEMES["neon"])


def test_fern_uses_barnsleys_table() -> None:
    """The default settings give exactly the published numbers."""
    np.testing.assert_array_equal(
        BarnsleyFern().rules(),
        [
            [0, 0, 0, 0.16, 0],
            [0.85, 0.04, -0.04, 0.85, 1.6],
            [0.2, -0.26, 0.23, 0.22, 1.6],
            [-0.15, 0.28, 0.26, 0.24, 0.44],
        ],
    )


def test_fern_has_the_known_size() -> None:
    """The points fill the well-known area of the fern and do not leave it."""
    x, y = next(BarnsleyFern(points=1).batches())
    np.testing.assert_allclose([x.min(), x.max()], [-2.182, 2.656], atol=0.03)
    np.testing.assert_allclose([y.min(), y.max()], [0, 9.998], atol=0.03)


def test_fern_chooses_the_rules_with_the_right_chances() -> None:
    """From (0, 0), each rule leads to its own place, so the places can be counted."""
    zeros = np.zeros(100_000)
    _, y = BarnsleyFern().jump(zeros, zeros, np.random.default_rng(seed=0))
    # The smaller copy and the left leaf both start at 1.6.
    shares = [np.mean(y == height) for height in (0, 1.6, 0.44)]
    np.testing.assert_allclose(shares, [0.01, 0.92, 0.07], atol=0.005)


def test_fern_rules_always_shrink() -> None:
    """At the ends of all ranges, every rule moves two points closer together."""
    for growth, bend, leaf_size, leaf_angle in product(
        (0.78, 0.92), (-0.3, 0.0, 0.3), (0.6, 1.5), (-60.0, 0.0, 60.0)
    ):
        fern = BarnsleyFern(growth=growth, bend=bend, leaf_size=leaf_size, leaf_angle=leaf_angle)
        matrices = fern.rules()[:, :4].reshape(4, 2, 2)
        assert np.linalg.norm(matrices, ord=2, axis=(1, 2)).max() < 1


def test_straight_fern_with_leaf_pairs_stands_upright() -> None:
    """Without a bend, the highest point is right above the start of the stem."""
    x, y = next(BarnsleyFern(points=1, bend=0.0, right_leaf_height=1.6).batches())
    top = y.argmax()
    np.testing.assert_allclose([x[top], y[top]], [0, 1.6 / (1 - 0.85)], atol=0.03)
