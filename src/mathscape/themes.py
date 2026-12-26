"""Color themes. Every theme works with every painter."""

from dataclasses import dataclass
from typing import TypeAlias

import matplotlib
from matplotlib.colors import Colormap, LinearSegmentedColormap

ColorStop: TypeAlias = tuple[float, str]


@dataclass(frozen=True, slots=True)
class Gradient:
    """Colors for pictures where every pixel has a value from 0 to 1.

    Attributes:
        colors: Name of a built-in matplotlib colormap, or (position, hex color)
            stops from 0 (background) to 1 (brightest part).
        smooth: Blend the colors if true, show separate bands if false.
        gamma: Brightness curve. Below 1 brightens the faint parts.
        iterations: Default level of detail for fractals. Separate bands look
            better with fewer iterations.
    """

    colors: str | tuple[ColorStop, ...]
    smooth: bool = True
    gamma: float = 0.55
    iterations: int = 200

    def colormap(self) -> Colormap:
        """Build the matplotlib colormap.

        Returns:
            A colormap from [0, 1] to colors.
        """
        if isinstance(self.colors, str):
            return matplotlib.colormaps[self.colors]
        return LinearSegmentedColormap.from_list("mathscape", self.colors, N=1024)


@dataclass(frozen=True, slots=True)
class LineColors:
    """Hex colors for pictures that are drawn with lines.

    Attributes:
        background: Fill color of the whole picture.
        axis: Color of faint helper lines. Keep it close to the background.
        lines: Two colors that the lines use in turn.
        glows: Colors of the two glowing points.
    """

    background: str
    axis: str
    lines: tuple[str, str]
    glows: tuple[str, str]


@dataclass(frozen=True, slots=True)
class Theme:
    """One color theme.

    Attributes:
        gradient: Used by the field and density painters.
        line_colors: Used by the curve painter.
    """

    gradient: Gradient
    line_colors: LineColors


def _blend(*colors: str) -> tuple[ColorStop, ...]:
    """Place five colors at the positions that suit the gamma of 0.55."""
    return tuple(zip((0.0, 0.3, 0.55, 0.8, 1.0), colors, strict=True))


THEMES = {
    "classic": Theme(
        Gradient(((0.0, "#0b1020"), (0.3, "#192238"), (0.7, "#00c7d8"), (1.0, "#e5ad00"))),
        LineColors("#0b1020", "#192238", ("#00c7d8", "#e5ad00"), ("#00c7d8", "#ffc400")),
    ),
    "viridis": Theme(
        Gradient("viridis", smooth=False, gamma=1.0, iterations=100),
        LineColors("#1c0a26", "#33163f", ("#35b779", "#fde725"), ("#7ad9a8", "#fff27a")),
    ),
    "ember": Theme(
        Gradient(_blend("#0d0711", "#3a0f2b", "#b8323a", "#f7a340", "#fff1cf")),
        LineColors("#140a0a", "#2c1816", ("#ff5a36", "#ffb347"), ("#ff7a5c", "#ffd08a")),
    ),
    "frost": Theme(
        Gradient(_blend("#070b1a", "#1c2f63", "#5b7fd1", "#c3b5f2", "#ffffff")),
        LineColors("#070b1a", "#16203d", ("#5b7fd1", "#d8d0f8"), ("#9bb4ec", "#ffffff")),
    ),
    "aurora": Theme(
        Gradient(_blend("#04141a", "#143a52", "#5a5ce0", "#2ee6a6", "#eafff5")),
        LineColors("#04141a", "#0f2a32", ("#2ee6a6", "#7a7cff"), ("#7dffd0", "#a9aaff")),
    ),
    "neon": Theme(
        Gradient(_blend("#0d0718", "#3b1466", "#ff3d9a", "#4cc9f0", "#f0fbff")),
        LineColors("#0d0718", "#21153a", ("#ff3d9a", "#4cc9f0"), ("#ff7dbb", "#8be0ff")),
    ),
    "moonlight": Theme(
        Gradient(_blend("#0c0e12", "#252c38", "#6f86a8", "#c5d0e0", "#ffffff")),
        LineColors("#0c0e12", "#1d2129", ("#e8ecf4", "#6f86a8"), ("#ffffff", "#9fb6d8")),
    ),
    "paper": Theme(
        Gradient(_blend("#f5efe3", "#ecd3b4", "#c8553d", "#6b3f55", "#1f3a5f")),
        LineColors("#f5efe3", "#e2d9c6", ("#1f3a5f", "#c8553d"), ("#1f3a5f", "#c8553d")),
    ),
}
