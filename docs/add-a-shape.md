# Add your own shape

A new shape needs one new file and two small changes in the registry.
Sizes, colors, file types, `--help` and error messages then work without extra code.

This guide adds a spirograph, the pattern that you draw with a pen in a rolling toy wheel.

## 1. Choose a painter

A painter turns numbers into a picture. Pick the one that fits your formula.

| Painter | Your shape gives | Examples |
| --- | --- | --- |
| `paint_field` | One value from 0 to 1 for each point of the picture | Julia, Mandelbrot |
| `paint_curves` | Lines, as x and y positions | Lorenz, spirograph |
| `paint_density` | Millions of points, in groups | Clifford |

If your fractal repeats `z -> z^2 + c`, start from `EscapeTimeShape` in `shapes/escape_time.py` instead. `shapes/julia.py` shows how short that is.

## 2. Write the shape

Create `src/mathscape/shapes/spirograph.py`:

```python
"""Spirograph patterns."""

from dataclasses import dataclass

import numpy as np
from PIL import Image

from mathscape.canvas import Canvas
from mathscape.options import number, option, whole_number
from mathscape.painters import paint_curves
from mathscape.shapes.base import Shape
from mathscape.themes import Theme


@dataclass(frozen=True, slots=True, kw_only=True)
class Spirograph(Shape):
    """The path of a pen in a small wheel that rolls inside a ring."""

    name = "spirograph"
    summary = "Spirograph, the pattern of a rolling wheel"
    default_theme = "neon"

    ring: int = option(96, "teeth on the ring", whole_number(10, 500))
    wheel: int = option(35, "teeth on the wheel", whole_number(3, 499))
    pen: float = option(0.8, "distance of the pen from the wheel center", number(0.1, 3))

    def render(self, canvas: Canvas, theme: Theme) -> Image.Image:
        """Draw the pattern. See the base class."""
        if self.wheel >= self.ring:
            raise ValueError("the wheel must be smaller than the ring")
        # The pattern closes after this many turns around the ring.
        turns = self.wheel // np.gcd(self.ring, self.wheel)
        angle = np.linspace(0, 2 * np.pi * turns, 400 * turns)
        distance = self.ring - self.wheel
        # Two pens, one a little closer to the center, give both line colors.
        pens = self.wheel * self.pen * np.array([[1.0], [0.7]])
        roll = angle * distance / self.wheel
        x = distance * np.cos(angle) + pens * np.cos(roll)
        y = distance * np.sin(angle) - pens * np.sin(roll)
        return paint_curves(x, y, canvas, theme.line_colors)
```

What the parts do:

- `name` is the command. This one is `mathscape spirograph`.
- Each `option` becomes a command line option. It takes the default value, the help text and a function that checks what the user typed.
- `render` does the math and calls the painter.
- A `ValueError` in `render` is shown to the user as a short message.

## 3. Register it

In `src/mathscape/registry.py`, import the class and add it to the list:

```python
from mathscape.shapes.spirograph import Spirograph
```

```python
    shape.name: shape for shape in (Julia, Mandelbrot, Lorenz, Clifford, Spirograph)
```

## 4. Try it

```bash
uv run mathscape spirograph
uv run mathscape spirograph --ring 105 --wheel 64 --theme aurora
uv run mathscape spirograph --help
```

## 5. Check it

```bash
uv run ruff format
uv run ruff check
uv run ty check
uv run pytest
```

The tests draw every registered shape with every theme, so your shape is included automatically.

Then add a picture and its command to the gallery in the README, and open a pull request.
Please keep gallery pictures small: 1280x720, saved as WebP.
