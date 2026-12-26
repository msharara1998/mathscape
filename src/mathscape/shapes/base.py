"""What every shape has in common."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import ClassVar

from PIL import Image

from mathscape.canvas import Canvas
from mathscape.themes import Theme


@dataclass(frozen=True, slots=True, kw_only=True)
class Shape(ABC):
    """A picture from mathematics, with its settings as fields.

    Subclasses are dataclasses. Each field made with ``mathscape.options.option``
    becomes a command line option.

    Attributes:
        name: Command that draws the shape, such as ``julia``.
        summary: One line that describes the shape.
        default_theme: Key of ``mathscape.themes.THEMES``.
    """

    name: ClassVar[str]
    summary: ClassVar[str]
    default_theme: ClassVar[str] = "classic"

    @abstractmethod
    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the shape, usually with one of the painters.

        Args:
            canvas: Size of the picture.
            theme: Colors to use.

        Returns:
            The finished picture.

        Raises:
            ValueError: If the settings give no useful picture. The message is
                shown to the user.
        """
