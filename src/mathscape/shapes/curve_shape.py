"""Base class for shapes that are made of lines."""

from abc import abstractmethod
from dataclasses import dataclass
from typing import ClassVar

from PIL import Image

from mathscape.canvas import Canvas, FloatArray
from mathscape.options import Number, option
from mathscape.painters import paint_curves
from mathscape.shapes.base import Shape
from mathscape.themes import Theme


@dataclass(frozen=True, slots=True, kw_only=True)
class CurveShape(Shape):
    """A shape made of one or more lines.

    Attributes:
        keep_proportions: Keep circles round if true, stretch the shape until it
            fills the picture if false.
        trim_outliers: Let the outermost 0.5 % of the lines leave the picture.
        show_axis: Draw a faint vertical axis behind the lines.
        glow_positions: Up to two glowing points. Each is a line number and a
            position along that line from 0 to 1.
    """

    keep_proportions: ClassVar[bool] = False
    trim_outliers: ClassVar[bool] = False
    show_axis: ClassVar[bool] = False
    glow_positions: ClassVar[tuple[tuple[int, float], ...]] = ()

    rotation: float = option(0.0, "counter-clockwise rotation in degrees", Number())

    @abstractmethod
    def trace(self) -> tuple[FloatArray, FloatArray]:
        """Calculate the lines.

        Returns:
            The x and y positions, each as an array of shape (lines, points).

        Raises:
            ValueError: If the settings give no useful lines.
        """

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the lines with the curve painter. See the base class."""
        x, y = self.trace()
        return paint_curves(
            x,
            y,
            canvas,
            theme.line_colors,
            rotation=self.rotation,
            keep_proportions=self.keep_proportions,
            trim_outliers=self.trim_outliers,
            show_axis=self.show_axis,
            glow_positions=self.glow_positions,
        )
