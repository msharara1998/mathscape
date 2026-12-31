"""Mathematical properties of the Rössler and Aizawa attractors."""

import numpy as np
import pytest

from mathscape.shapes.aizawa import Aizawa
from mathscape.shapes.rossler import Rossler


def test_rossler_rests_at_its_balance_point() -> None:
    """All speeds are zero at the known balance point in the middle of the spiral."""
    shape = Rossler()
    x = (shape.c - np.sqrt(shape.c**2 - 4 * shape.a * shape.b)) / 2
    state = np.array([[x], [-x / shape.a], [x / shape.a]])

    np.testing.assert_allclose(shape.speed(state), 0, atol=1e-12)


@pytest.mark.parametrize(("c", "rings"), [(2.5, 1), (3.5, 2)])
def test_rossler_rings_double_when_c_grows(c: float, rings: int) -> None:
    """The path closes after one round, and after two rounds for a larger c."""
    x = Rossler(c=c, lines=1, steps=6000).simulate()[0, 0]
    middle = x[1:-1]
    right_ends = middle[(middle > x[:-2]) & (middle > x[2:])]

    assert len(np.unique(right_ends.round(1))) == rings


def test_aizawa_is_symmetric_without_f() -> None:
    """Turning the start around the vertical axis turns the speed by the same angle."""
    shape = Aizawa(f=0)
    quarter_turn = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    state = np.array([[0.3], [0.5], [0.2]])

    np.testing.assert_allclose(shape.speed(quarter_turn @ state), quarter_turn @ shape.speed(state))


def test_aizawa_sinks_to_a_ring_for_small_a() -> None:
    """The ring lies at the height b, with the radius that the equations give."""
    shape = Aizawa(a=0.2, f=0, lines=2, steps=4000)
    # The paths need some time to reach the ring.
    x, y, z = shape.simulate()[:, :, -100:]
    push = shape.c + shape.a * shape.b - shape.b**3 / 3

    np.testing.assert_allclose(z, shape.b, atol=1e-3)
    np.testing.assert_allclose(x**2 + y**2, push / (1 + shape.e * shape.b), atol=1e-3)


@pytest.mark.parametrize(
    ("shape", "message"),
    [
        (Rossler(a=0.4, c=30, lines=1), "infinity"),
        (Aizawa(c=0, lines=1), "stop"),
    ],
)
def test_useless_settings_give_a_clear_error(shape: Rossler | Aizawa, message: str) -> None:
    """Paths without a picture are reported instead of drawn."""
    with pytest.raises(ValueError, match=message):
        shape.trace()
