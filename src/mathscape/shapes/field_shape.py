"""Base class for shapes that give one value for each point of the picture."""

from abc import abstractmethod
from dataclasses import dataclass

from PIL import Image

from mathscape.canvas import Canvas, ComplexArray, FloatArray
from mathscape.options import ComplexNumber, Number, WholeNumber, option
from mathscape.painters import paint_field
from mathscape.shapes.base import Shape
from mathscape.themes import Theme


@dataclass(frozen=True, slots=True, kw_only=True)
class FieldShape(Shape):
    """A shape that repeats a formula for each point of the plane."""

    center: complex = option(0j, "point in the middle of the picture", ComplexNumber())
    zoom: float = option(1.0, "how close to look; 2 is twice as close", Number(1e-3, 1e12))
    iterations: int | None = option(
        None,
        "level of detail; use more when you zoom in (default: chosen by the theme)",
        WholeNumber(1, 100_000),
    )

    @abstractmethod
    def values_at(self, points: ComplexArray, iterations: int, *, smooth: bool) -> FloatArray:
        """Calculate the value of each point.

        Args:
            points: Points of the plane.
            iterations: Largest number of times to repeat the formula.
            smooth: Return in-between values if true, whole steps if false.

        Returns:
            Values from 0 to 1, in the shape of ``points``.
        """

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the shape with the field painter. See the base class."""
        gradient = theme.gradient
        iterations = self.iterations or gradient.iterations

        def values_at(points: ComplexArray) -> FloatArray:
            return self.values_at(points, iterations, smooth=gradient.smooth)

        return paint_field(values_at, canvas, gradient, center=self.center, zoom=self.zoom)
