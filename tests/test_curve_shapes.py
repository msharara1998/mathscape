"""The spirograph and the harmonograph follow their mathematics."""

import numpy as np
import pytest

from mathscape.canvas import Canvas, FloatArray
from mathscape.shapes.harmonograph import Harmonograph
from mathscape.shapes.spirograph import Spirograph
from mathscape.themes import THEMES


def distance_from_center(shape: Spirograph) -> FloatArray:
    """Return how far each point of the pattern is from the center of the ring."""
    return np.hypot(*shape.trace())


@pytest.mark.parametrize(
    ("side", "nearest", "farthest"),
    # The wheel center is 61 or 131 from the ring center, and the pen is 28 from the wheel center.
    [("inside", 61 - 28, 61 + 28), ("outside", 131 - 28, 131 + 28)],
)
def test_spirograph_stays_between_two_circles(side: str, nearest: float, farthest: float) -> None:
    """The size of the wheels and the pen decides the size of the pattern."""
    distance = distance_from_center(Spirograph(side=side, pens=1))
    assert distance.min() == pytest.approx(nearest, abs=0.01)
    assert distance.max() == pytest.approx(farthest, abs=0.01)


@pytest.mark.parametrize(
    ("ring", "wheel", "side", "tips"),
    [(96, 35, "inside", 96), (96, 36, "inside", 8), (96, 60, "outside", 8)],
)
def test_spirograph_closes_with_the_right_number_of_tips(
    ring: int, wheel: int, side: str, tips: int
) -> None:
    """A common divisor of the teeth gives a simpler pattern."""
    shape = Spirograph(ring=ring, wheel=wheel, side=side, pens=1)
    x, y = shape.trace()
    assert (x[0, 0], y[0, 0]) == pytest.approx((x[0, -1], y[0, -1]))
    # The last point repeats the first one.
    distance = distance_from_center(shape)[0, :-1]
    is_tip = (distance > np.roll(distance, 1)) & (distance >= np.roll(distance, -1))
    assert is_tip.sum() == tips


def test_half_size_wheel_draws_a_straight_line() -> None:
    """A point on the edge of a wheel that is half as large as the ring moves straight."""
    x, y = Spirograph(ring=100, wheel=50, pen=1, pens=1).trace()
    assert np.ptp(x) == pytest.approx(200)
    assert np.abs(y).max() < 1e-9


def test_twist_turns_the_line_of_the_next_pen() -> None:
    """Without a gap, the second line is the first one after a rotation."""
    x, y = Spirograph(pen_gap=0, twist=90).trace()
    np.testing.assert_allclose((x[1], y[1]), (-y[0], x[0]), atol=1e-9)


def test_wheel_must_fit_inside_the_ring() -> None:
    """A wheel that is too large is only allowed on the outside."""
    with pytest.raises(ValueError, match="smaller than the ring"):
        Spirograph(ring=30, wheel=30).trace()
    assert Spirograph(ring=30, wheel=40, side="outside").trace()[0].size


def test_harmonograph_without_changes_repeats_itself() -> None:
    """Whole speeds without loss of energy give the same closed curve in every turn."""
    x, y = Harmonograph(decay=0, detune=0, turns=2).trace()
    middle = x.shape[1] // 2
    spread = np.ptp(x)
    for values in (x, y):
        assert np.abs(values[:, 0] - values[:, -1]).max() < 1e-9 * spread
        assert np.ptp(values[:, :middle]) == pytest.approx(np.ptp(values[:, middle:]), rel=1e-3)


def test_harmonograph_fades_to_the_center() -> None:
    """The swings get smaller, and the pen stops when they are very small."""
    x, _ = Harmonograph(decay=0.1, turns=60).trace()
    tenth = x.shape[1] // 10
    assert np.abs(x[:, -tenth:]).max() < 0.1 * np.abs(x[:, :tenth]).max()


def test_harmonograph_needs_more_than_a_straight_line() -> None:
    """Equal swings in both directions give a clear message."""
    with pytest.raises(ValueError, match="two different speeds"):
        Harmonograph(speed_a=3, speed_b=3, second_swing=0).trace()


@pytest.mark.parametrize(
    "shape",
    [
        Spirograph(ring=499, wheel=498, side="outside", pens=1),
        Harmonograph(speed_a=8, speed_b=8, turns=60, decay=0, lines=1),
    ],
)
def test_extreme_settings_give_a_picture(shape: Spirograph | Harmonograph) -> None:
    """The longest lines are still quick to calculate and draw."""
    assert shape.trace()[0].size <= 100_001
    assert shape.render(Canvas(320, 180), THEMES["neon"]).size == (320, 180)
