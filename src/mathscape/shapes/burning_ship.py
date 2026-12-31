"""The Burning Ship fractal."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import ComplexArray
from mathscape.options import Choice, ComplexNumber, Number, WholeNumber, option
from mathscape.shapes.escape_time import EscapeTimeShape


@dataclass(frozen=True, slots=True, kw_only=True)
class BurningShip(EscapeTimeShape):
    """The Burning Ship: a Mandelbrot set whose z loses its minus signs before each step.

    The picture is a mirror image of the formula, because the ship would be upside
    down otherwise. ``center`` is a position in the picture: a detail above the
    middle has a larger second part, and the shape reverses its sign to get c.
    """

    name = "burning-ship"
    summary = "Burning Ship, a fractal that looks like a ship on fire"
    default_theme = "ember"
    # The inside is large and flat, so it gets the calm background color.
    inside_value = 0.0

    # Shows the ship on the left tip of the fractal, which has the most detail.
    center: complex = option(
        -1.755 + 0.035j,
        "point in the middle of the picture; right and up are positive, so add 0.01j to look"
        " a little higher",
        ComplexNumber(),
    )
    zoom: float = option(
        19.0,
        "how close to look; 2 is twice as close as 1, and 0.7 shows the whole fractal",
        Number(1e-3, 1e12),
    )
    iterations: int | None = option(
        100,
        "level of detail; use 300 or more when you zoom in, and fewer if the picture is too dark",
        WholeNumber(10, 100_000),
    )
    power: int = option(
        2,
        "power of z in the formula; 2 gives the ship, and other values give rounder shapes"
        " (look at them with center 0 and zoom 0.6)",
        WholeNumber(2, 12),
    )
    absolute: str = option(
        "both",
        "part of z that loses its minus sign; both gives the ship, real or imaginary gives"
        " a related fractal (look at it with center -0.5 and zoom 0.7)",
        Choice(("both", "real", "imaginary")),
    )

    def start(self, points: ComplexArray) -> tuple[ComplexArray, ComplexArray]:
        """Start at 0 and add the mirrored point. See the base class."""
        return np.zeros_like(points), np.conj(points)

    def fold(self, z: ComplexArray) -> ComplexArray:
        """Remove the minus signs. See the base class."""
        folded = z.copy()
        if self.absolute != "imaginary":
            folded.real = np.abs(z.real)
        if self.absolute != "real":
            folded.imag = np.abs(z.imag)
        return folded
