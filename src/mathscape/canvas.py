"""Size of the picture, and the number types that shapes and painters share."""

from dataclasses import dataclass
from typing import TypeAlias

import numpy as np
from numpy.typing import NDArray
from PIL import Image

FloatArray: TypeAlias = NDArray[np.float64]
ComplexArray: TypeAlias = NDArray[np.complex128]


@dataclass(frozen=True, slots=True)
class Canvas:
    """Size of the finished picture and of the larger one that is drawn first.

    Attributes:
        width: Width of the finished picture in pixels.
        height: Height of the finished picture in pixels.
        scale: The picture is drawn this many times larger and then shrunk,
            which gives smooth edges.
    """

    width: int
    height: int
    scale: int = 2

    @property
    def draw_width(self) -> int:
        """Width of the enlarged drawing in pixels."""
        return self.width * self.scale

    @property
    def draw_height(self) -> int:
        """Height of the enlarged drawing in pixels."""
        return self.height * self.scale

    def finish(self, pixels: NDArray[np.uint8]) -> Image.Image:
        """Shrink the enlarged drawing to the finished size.

        Args:
            pixels: Array of shape (draw_height, draw_width, 3 or 4).

        Returns:
            An RGB image of the finished size.
        """
        image = Image.fromarray(pixels).convert("RGB")
        return image.resize((self.width, self.height), Image.Resampling.LANCZOS)
