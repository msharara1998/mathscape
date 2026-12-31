"""The Burning Ship and the Newton fractal follow their mathematics."""

import numpy as np
import pytest

from mathscape.canvas import Canvas
from mathscape.shapes.burning_ship import BurningShip
from mathscape.shapes.mandelbrot import Mandelbrot
from mathscape.shapes.newton import Newton
from mathscape.themes import THEMES

SMALL = Canvas(64, 36, 1)


def test_ship_stands_upright() -> None:
    """The point -0.5+0.5j of the formula escapes, and it is below the middle of the picture."""
    values = BurningShip().values_at(np.array([-0.5 - 0.5j, -0.5 + 0.5j]), 200, smooth=True)
    assert values[0] > 0
    assert values[1] == 0


def test_ship_without_minus_signs_equals_mandelbrot() -> None:
    """On the right half of the real axis, z is never negative, so nothing is folded."""
    points = np.linspace(0.3, 2, 20).astype(np.complex128)
    ship = BurningShip().values_at(points, 100, smooth=True)
    np.testing.assert_allclose(ship, Mandelbrot().values_at(points, 100, smooth=True))


@pytest.mark.parametrize(
    ("absolute", "expected"), [("both", 3 + 4j), ("real", 3 - 4j), ("imaginary", -3 + 4j)]
)
def test_absolute_selects_the_folded_part(absolute: str, expected: complex) -> None:
    """Only the chosen part loses its minus sign, and the input stays as it is."""
    z = np.array([-3 - 4j])
    assert BurningShip(absolute=absolute).fold(z)[0] == expected
    assert z[0] == -3 - 4j


def test_newton_counts_the_steps() -> None:
    """From 2, the results are 1.417, 1.111, 1.011, 1.0001 and 1.0, so the sixth step is tiny."""
    values = Newton().values_at(np.array([1, 2, 0], dtype=complex), 40, smooth=False)
    np.testing.assert_allclose(values * 40, [1, 6, 40])


@pytest.mark.parametrize("power", [3, 5, 12])
def test_newton_has_one_arm_for_each_solution(power: int) -> None:
    """A turn by one arm does not change the picture."""
    points = np.random.default_rng(0).uniform(0.5, 1.5, 200) * np.exp(0.3j)
    turned = points * np.exp(2j * np.pi / power)
    shape = Newton(power=power)
    np.testing.assert_allclose(
        shape.values_at(points, 100, smooth=True),
        shape.values_at(turned, 100, smooth=True),
        atol=1e-3,
    )


@pytest.mark.parametrize("relaxation", [1, 0.6, 1 + 0.5j])
def test_smooth_newton_has_no_bands(relaxation: complex) -> None:
    """Between neighboring points the count never jumps, although it covers several steps."""
    points = np.linspace(1.01, 1.6, 20_000).astype(np.complex128)
    steps = Newton(relaxation=relaxation).values_at(points, 200, smooth=True) * 200
    assert np.ptp(steps) > 2
    assert np.abs(np.diff(steps)).max() < 0.05


@pytest.mark.parametrize(
    ("shape", "message"),
    [
        (Newton(relaxation=0j), "never settle"),
        (Newton(relaxation=2 + 0j), "never settle"),
        (Newton(relaxation=0.1 + 0j), "at least 132 iterations"),
    ],
)
def test_newton_refuses_empty_pictures(shape: Newton, message: str) -> None:
    """The message says what to change."""
    with pytest.raises(ValueError, match=message):
        shape.render(SMALL, THEMES["aurora"])


def test_suggested_iterations_give_a_picture() -> None:
    """The number in the error message is enough."""
    image = Newton(relaxation=0.1 + 0j, iterations=132).render(SMALL, THEMES["aurora"])
    assert np.asarray(image).std() > 2
