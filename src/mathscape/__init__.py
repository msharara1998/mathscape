"""Create wallpapers from famous shapes in mathematics."""

from mathscape.canvas import Canvas
from mathscape.factory import create_shape
from mathscape.registry import SHAPES
from mathscape.schema import describe_shape
from mathscape.themes import THEMES

__all__ = ["SHAPES", "THEMES", "Canvas", "create_shape", "describe_shape"]
