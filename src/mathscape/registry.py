"""The list of all shapes. Add a new shape here to give it a command."""

from mathscape.shapes.aizawa import Aizawa
from mathscape.shapes.barnsley_fern import BarnsleyFern
from mathscape.shapes.base import Shape
from mathscape.shapes.burning_ship import BurningShip
from mathscape.shapes.clifford import Clifford
from mathscape.shapes.de_jong import DeJong
from mathscape.shapes.harmonograph import Harmonograph
from mathscape.shapes.julia import Julia
from mathscape.shapes.lorenz import Lorenz
from mathscape.shapes.mandelbrot import Mandelbrot
from mathscape.shapes.newton import Newton
from mathscape.shapes.rossler import Rossler
from mathscape.shapes.spirograph import Spirograph

SHAPES: dict[str, type[Shape]] = {
    shape.name: shape
    for shape in (
        Julia,
        Mandelbrot,
        BurningShip,
        Newton,
        Lorenz,
        Rossler,
        Aizawa,
        Spirograph,
        Harmonograph,
        Clifford,
        DeJong,
        BarnsleyFern,
    )
}
