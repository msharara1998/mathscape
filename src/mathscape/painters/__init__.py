"""Painters turn the numbers of a shape into a picture.

- ``paint_field``: the shape gives one value for each pixel.
- ``paint_curves``: the shape gives lines.
- ``paint_density``: the shape gives very many points.
"""

from mathscape.painters.curve import paint_curves
from mathscape.painters.density import paint_density
from mathscape.painters.field import paint_field

__all__ = ["paint_curves", "paint_density", "paint_field"]
