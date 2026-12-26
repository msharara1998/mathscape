"""The list of all shapes. Add a new shape here to give it a command."""

from mathscape.shapes.base import Shape
from mathscape.shapes.clifford import Clifford
from mathscape.shapes.julia import Julia
from mathscape.shapes.lorenz import Lorenz
from mathscape.shapes.mandelbrot import Mandelbrot

SHAPES: dict[str, type[Shape]] = {
    shape.name: shape for shape in (Julia, Mandelbrot, Lorenz, Clifford)
}
