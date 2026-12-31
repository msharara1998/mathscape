# Add your own shape

A new shape needs one new file and two small changes in the registry.
Sizes, colors, file types, `--help` and error messages then work without extra code.

This guide adds a rose, a flower that you draw with one cosine wave.

## 1. Choose a base class

A base class does the common work. You only write the math. Pick the one that fits your formula.

| Base class | You write | The picture shows | Examples |
| --- | --- | --- | --- |
| `EscapeTimeShape` | `start`: the first `z` and the `c` of each point | How fast each point flies away | Julia, Mandelbrot, Burning Ship |
| `FieldShape` | `values_at`: one value from 0 to 1 for each point | The values as colors | Newton fractal |
| `CurveShape` | `trace`: lines, as x and y positions | Thin lines | Spirograph, harmonograph |
| `FlowShape` | `start` and `speed`: where the lines start, and how fast x, y and z change | Paths in space | Lorenz, Rössler, Aizawa |
| `PointShape` | `jump`: the next position of each point | Where millions of points land | Clifford, De Jong, Barnsley fern |

Each base class is a file in `src/mathscape/shapes/`. If none of them fits, start from `Shape` in `base.py` and call a painter yourself.

## 2. Write the shape

Create `src/mathscape/shapes/rose.py`:

```python
"""Rose curves."""

from dataclasses import dataclass

import numpy as np

from mathscape.canvas import FloatArray
from mathscape.options import Number, WholeNumber, option
from mathscape.shapes.curve_shape import CurveShape


@dataclass(frozen=True, slots=True, kw_only=True)
class Rose(CurveShape):
    """A flower: the distance from the center follows a cosine wave."""

    name = "rose"
    summary = "Rose curve, a flower made of one wave"
    default_theme = "neon"
    keep_proportions = True

    waves: int = option(7, "waves in one turn; it sets the number of petals", WholeNumber(2, 60))
    heart: float = option(0.3, "size of the opening in the middle", Number(0, 5))
    lines: int = option(12, "number of flowers inside each other", WholeNumber(1, 100))

    def trace(self) -> tuple[FloatArray, FloatArray]:
        """Draw flowers of different sizes. See the base class."""
        angle = np.linspace(0, 2 * np.pi, 400 * self.waves)
        sizes = np.linspace(1, 0.4, self.lines)[:, np.newaxis]
        distance = sizes * (self.heart + np.cos(self.waves * angle))
        return distance * np.cos(angle), distance * np.sin(angle)
```

What the parts do:

- `name` is the command. This one is `mathscape rose`.
- Each `option` is a setting. It takes the default value, the help text and a value type, which checks what the user typed. The value types are `Number`, `WholeNumber`, `ComplexNumber` and `Choice`.
- `trace` does the math. The base class adds the setting `--rotation` and calls the painter.
- If some settings give no useful picture, raise a `ValueError`. The user sees it as a short message.

## 3. Register it

In `src/mathscape/registry.py`, import the class and add it to the list:

```python
from mathscape.shapes.rose import Rose
```

The command, `--help`, `create_shape("rose")` and `describe_shape("rose")` then work without extra code.

## 4. Try it

```bash
uv run mathscape rose
uv run mathscape rose --waves 12 --heart 1.5 --theme aurora
uv run mathscape rose --help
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
