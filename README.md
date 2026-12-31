# mathscape

[![GitHub release](https://img.shields.io/github/v/release/msharara1998/mathscape?label=release&logo=github&cacheSeconds=3600)](https://github.com/msharara1998/mathscape/releases)
[![PyPI version](https://img.shields.io/pypi/v/mathscape?label=pypi&cacheSeconds=3600)](https://pypi.org/project/mathscape/)
[![Python versions](https://img.shields.io/pypi/pyversions/mathscape)](https://pypi.org/project/mathscape/)
[![License: MIT](https://img.shields.io/github/license/msharara1998/mathscape)](https://github.com/msharara1998/mathscape/blob/main/LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/msharara1998/mathscape/checks.yml?branch=main&label=CI&logo=github)](https://github.com/msharara1998/mathscape/actions/workflows/checks.yml)

Create wallpapers from famous shapes in mathematics, with one command.

![White and blue spirals on a dark blue background](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/julia-frost.webp)

Each picture comes from a short formula, repeated many times. Change one number and you get a new picture.

## What you need

You need [uv](https://docs.astral.sh/uv/), a free tool that installs Python and everything else for you.

Install uv on Linux or macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Install uv on Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then open a new terminal. If something goes wrong, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## Quick start

1. Install mathscape:

   ```bash
   uv tool install mathscape
   ```

2. Create your first wallpaper:

   ```bash
   mathscape julia
   ```

3. Open `julia.png` in the current folder. That is your wallpaper, 1920x1080 pixels.

4. Try another shape, other colors and a 4K size:

   ```bash
   mathscape lorenz --theme ember --resolution 4k
   ```

To get a newer version later, run `uv tool upgrade mathscape`. The [release notes](#release-notes) show what changed. To remove it, run `uv tool uninstall mathscape`.
If you use pip and Python 3.10 or newer, `pip install mathscape` works too.

## Shapes

| Shape | Command | What it looks like |
| --- | --- | --- |
| [Julia set](#julia-set) | `mathscape julia` | Endless spirals |
| [Mandelbrot set](#mandelbrot-set) | `mathscape mandelbrot` | The most famous fractal, with new detail at every zoom |
| [Burning Ship](#burning-ship) | `mathscape burning-ship` | A ship on fire, with thin masts |
| [Newton fractal](#newton-fractal) | `mathscape newton` | Glowing chains and pinwheels |
| [Lorenz attractor](#lorenz-attractor) | `mathscape lorenz` | A butterfly made of thin lines |
| [Rössler attractor](#rössler-attractor) | `mathscape rossler` | A flat spiral with one fold |
| [Aizawa attractor](#aizawa-attractor) | `mathscape aizawa` | A ball of lines with a tube inside |
| [Spirograph](#spirograph) | `mathscape spirograph` | The pattern of a rolling toy wheel |
| [Harmonograph](#harmonograph) | `mathscape harmonograph` | Loops that slowly fade to the center |
| [Clifford attractor](#clifford-attractor) | `mathscape clifford` | Soft folds, like silk |
| [De Jong attractor](#de-jong-attractor) | `mathscape dejong` | Thin, folded ribbons |
| [Barnsley fern](#barnsley-fern) | `mathscape fern` | A plant made of smaller copies of itself |

Run `mathscape list` to see all shapes, and `mathscape julia --help` to see the options of one shape.
The pictures below are small previews. The commands create the full 1920x1080 pictures.

### Julia set

Take a point, square it, add a fixed number `c`, and repeat. The colors show how fast each point flies away.

![Two large white and blue spirals](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/julia-frost.webp)

```bash
mathscape julia --theme frost --c=-0.7269+0.2j --output julia-frost.png
```

![Cream and red pinwheels on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/julia-ember.webp)

```bash
mathscape julia --theme ember --c=-0.4+0.59j --zoom 0.9 --output julia-ember.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--c` | The number that decides the shape | `-0.79+0.15j` |
| `--center` | The point in the middle of the picture | `0` |
| `--zoom` | How close to look. `2` is twice as close | `1` |
| `--power` | The power of `z` in the formula, from 2 to 12. It sets the number of arms. Each power needs its own `--c` | `2` |
| `--iterations` | Level of detail. Use more when you zoom in | set by the theme |

### Mandelbrot set

The same formula, but now `c` changes across the picture and every point starts at 0. You can zoom in and keep finding new detail.

![The Mandelbrot set with a glowing blue edge](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/mandelbrot-frost.webp)

```bash
mathscape mandelbrot --output mandelbrot-frost.png
```

![A cyan spiral that looks like the tail of a seahorse](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/mandelbrot-tail.webp)

```bash
mathscape mandelbrot --theme classic --center=-0.7435+0.1314j --zoom 700 --iterations 500 --output mandelbrot-tail.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--center` | The point in the middle of the picture | `-0.65` |
| `--zoom` | How close to look. `2` is twice as close | `0.7` |
| `--power` | The power of `z` in the formula, from 2 to 12. `4` gives three large bulbs. Use it with `--center 0 --zoom 1` | `2` |
| `--z-start` | The first value of `z`. Other values than `0` bend and break the set. Try `0.4+0.3j` | `0` |
| `--iterations` | Level of detail. Use 500 or more when you zoom in | `50` |

### Burning Ship

The Mandelbrot formula with one more step: before each square, `z` loses its minus signs. This small change turns the round set into a ship on fire.

![A black ship with glowing orange masts on dark red](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/burning-ship-ember.webp)

```bash
mathscape burning-ship --output burning-ship-ember.png
```

![A small ship with two very tall pink masts on dark purple](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/burning-ship-neon.webp)

```bash
mathscape burning-ship --theme neon --center=-1.862+0.007j --zoom 115 --output burning-ship-neon.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--center` | The point in the middle of the picture. Right and up are positive | `-1.755+0.035j` |
| `--zoom` | How close to look. `0.7` with `--center=-0.5` shows the whole fractal | `19` |
| `--iterations` | Level of detail. Use 300 or more when you zoom in, and fewer if the picture is too dark | `100` |
| `--absolute` | The part of `z` that loses its minus sign: `both`, `real` or `imaginary`. Look at the last two with `--center=-0.5 --zoom 0.7` | `both` |
| `--power` | The power of `z`, from 2 to 12. Look at values above 2 with `--center 0 --zoom 0.6` | `2` |

### Newton fractal

Newton's method solves an equation step by step. Here the equation is `z³ = 1`, which has three solutions. The colors show how many steps each point needs. Between the solutions, the points cannot decide, and glowing chains appear.

![Green and violet chains that meet in the middle, on dark blue](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/newton-aurora.webp)

```bash
mathscape newton --output newton-aurora.png
```

![A glowing orange pinwheel with five curved arms on red](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/newton-ember.webp)

```bash
mathscape newton --theme ember --power 5 --relaxation 1+0.5j --iterations 80 --output newton-ember.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--power` | The power of `z` in the equation, from 3 to 12. It sets the number of arms | `3` |
| `--relaxation` | The length of each step. `1.5` makes the chains wider, and `1+0.5j` bends them into spirals | `1` |
| `--offset` | A number added after each step. Values such as `0.3` open the chains and stretch the pattern to one side | `0` |
| `--center` | The point in the middle of the picture | `0` |
| `--zoom` | How close to look. `2` is twice as close | `1` |
| `--iterations` | The largest number of steps. Use more if the picture is too bright, and fewer if it is too dark | `40` |

### Lorenz attractor

In 1963, the weather scientist Edward Lorenz wrote three short equations that describe moving air. Their path looks like a butterfly. The lines start very close together and still end up far apart. This is called the butterfly effect.

![Orange and yellow butterfly on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/lorenz-ember.webp)

```bash
mathscape lorenz --theme ember --rotation 0 --lines 10 --output lorenz-ember.png
```

![Navy and red butterfly on a cream background](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/lorenz-paper.webp)

```bash
mathscape lorenz --theme paper --rotation 70 --rho 35 --lines 8 --output lorenz-paper.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--rotation` | Turns the butterfly counter-clockwise, in degrees | `20` |
| `--lines` | Number of lines | `14` |
| `--steps` | Length of each line | `3000` |
| `--sigma`, `--rho`, `--beta` | The three numbers in the equations. `--rho` changes the shape the most. Try 28 to 60 | `10`, `28`, `2.667` |
| `--turn` | Walks around the butterfly, in degrees | `0` |
| `--tilt` | Looks from the side (`0`) up to the top (`90`), in degrees | `0` |
| `--time-step` | Time between two points of a line. Smaller is more exact, but the lines get shorter | `0.005` |

### Rössler attractor

In 1976, Otto Rössler looked for the simplest equations that still give chaos. The path turns in a flat spiral that grows. When it is too wide, it rises, folds over and starts again near the center.

![White and blue flat spiral with one raised fold on dark blue](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/rossler-frost.webp)

```bash
mathscape rossler --output rossler-frost.png
```

![Orange spiral that folds over itself, on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/rossler-ember.webp)

```bash
mathscape rossler --theme ember --a 0.3 --turn=-60 --tilt 78 --output rossler-ember.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--a` | How fast the spiral grows, from 0.05 to 0.4. `0.1` gives a single ring, `0.35` wild, high loops | `0.2` |
| `--b` | Calms the path, from 0.01 to 5. `1` or more leaves only a few flat rings | `0.2` |
| `--c` | How far the spiral grows before it folds, from 1 to 30. `3` gives two rings, `4` gives four, `5` or more gives chaos | `5.7` |
| `--turn` | Walks around the shape, in degrees | `0` |
| `--tilt` | Looks from the side (`0`) up to the top (`90`), in degrees | `65` |
| `--rotation` | Turns the picture counter-clockwise, in degrees | `0` |
| `--lines` | Number of lines | `8` |
| `--steps` | Length of each line | `8000` |
| `--time-step` | Time between two points of a line. Smaller is more exact, but the lines get shorter | `0.01` |

### Aizawa attractor

The path climbs through a narrow tube, spreads out at the top and circles down around the outside. Then it enters the tube again. Together, the lines form a ball with a tube through its center.

![Green and violet ball of thin lines with a twisted tube inside, on dark teal](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/aizawa-aurora.webp)

```bash
mathscape aizawa --output aizawa-aurora.png
```

![Pink and blue ring with a wide tube, seen from above, on dark purple](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/aizawa-neon.webp)

```bash
mathscape aizawa --theme neon --c 1 --turn 60 --tilt 35 --output aizawa-neon.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--a` | Height of the ball, from 0 to 1.5. Below `0.7` it sinks to a ring. From about `1.1` the paths can stop | `0.95` |
| `--b` | Height where the circles start to grow, from 0 to 2. `0.6` gives a thin tube, `1` or more a ring. Below about `0.6` the paths can stop | `0.7` |
| `--c` | Upward push, from 0 to 5. More makes the tube wider. Below about `0.5` the paths can stop | `0.6` |
| `--d` | How fast the paths turn, from 0 to 30. `1` gives a few large loops, `12` a dense, even net | `3.5` |
| `--e` | How much the top is pressed down, from 0 to 3. `0.1` gives a tall ball, `1` or more a ring | `0.25` |
| `--f` | How uneven the ball is, from -1 to 1. `0` is perfectly round, `0.5` is wild with a very thin tube | `0.1` |
| `--turn` | Walks around the shape, in degrees | `0` |
| `--tilt` | Looks from the side (`0`) up to the top (`90`), in degrees. A flat ring is easiest to see from `60` | `0` |
| `--rotation` | Turns the picture counter-clockwise, in degrees | `0` |
| `--lines` | Number of lines | `8` |
| `--steps` | Length of each line | `6000` |
| `--time-step` | Time between two points of a line. Smaller is more exact, but the lines get shorter | `0.01` |

### Spirograph

A small wheel rolls along a ring, and pens in the wheel draw lines. You may know the toy. Teeth numbers without a common divisor give the richest patterns.

![Pink and blue ring of fine loops on dark purple](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/spirograph-neon.webp)

```bash
mathscape spirograph --output spirograph-neon.png
```

![Navy and red star with 36 points on a cream background](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/spirograph-paper.webp)

```bash
mathscape spirograph --theme paper --ring 144 --wheel 52 --pen 1 --pens 10 --pen-gap 0.08 --output spirograph-paper.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--ring`, `--wheel` | Number of teeth. Together they decide the number of points and loops | `96`, `35` |
| `--side` | Rolls the wheel on the `inside` or the `outside` of the ring | `inside` |
| `--pen` | Distance of the first pen from the wheel center. `1` is the edge of the wheel. More gives larger loops | `0.8` |
| `--pens` | Number of pens. Each one draws a line | `2` |
| `--pen-gap` | Distance between the pens, toward the wheel center and past it | `0.24` |
| `--twist` | Turns the line of each next pen a little more, in degrees | `0` |
| `--rotation` | Turns the pattern counter-clockwise, in degrees | `0` |

### Harmonograph

A harmonograph is a drawing machine from the 19th century. Pendulums move its pen, and their swings slowly fade. The lines get closer and closer to the center.

![Silver loops that fade toward the center on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/harmonograph-moonlight.webp)

```bash
mathscape harmonograph --output harmonograph-moonlight.png
```

![Orange lines that look like a twisted shell on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/harmonograph-ember.webp)

```bash
mathscape harmonograph --theme ember --speed-a 1 --speed-b 2 --detune 0.004 --lines 3 --output harmonograph-ember.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--speed-a`, `--speed-b` | Speeds of the pendulums. Their ratio decides the form. Try small whole numbers | `2`, `3` |
| `--detune` | Small difference from the exact speeds. More makes the form drift and change | `0.001` |
| `--second-swing` | Strength of the second swing in each direction. `0` gives a simple form | `1` |
| `--start-angle` | Start angle of the first swings, in degrees. It changes the form | `0` |
| `--decay` | Loss of energy. More pulls the lines to the center faster | `0.0075` |
| `--turns` | Drawing time. More gives more lines | `32` |
| `--stretch` | Width of the swings. Use less than 1 for a phone screen | `1.7` |
| `--lines` | Number of lines | `2` |
| `--line-gap` | Difference in start angle between the lines, in degrees | `4.6` |
| `--rotation` | Turns the drawing counter-clockwise, in degrees | `0` |

### Clifford attractor

Millions of points jump around by a simple rule. Where many points land, the picture gets bright.

![Glowing orange folds on black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/clifford-ember.webp)

```bash
mathscape clifford --output clifford-ember.png
```

![Blue and green glass-like folds on dark teal](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/clifford-aurora.webp)

```bash
mathscape clifford --theme aurora --a 1.7 --b 1.7 --c 0.6 --d 1.2 --output clifford-aurora.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--a`, `--b`, `--c`, `--d` | The four numbers in the rule. `--a` and `--b` are the speed of the waves, `--c` and `--d` their strength. Try values from -2 to 2. Some give only a few dots, and then you get an error message | `-1.4`, `1.6`, `1`, `0.7` |
| `--rotation` | Turns the shape counter-clockwise, in degrees | `0` |
| `--points` | Millions of points. More gives less grain but takes longer | `40` |

### De Jong attractor

Millions of points jump around, as in the Clifford attractor, but the rule is different. Four waves of the same strength move each point. The result looks like thin, folded ribbons.

![Pink and light blue ribbons on dark purple](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/dejong-neon.webp)

```bash
mathscape dejong --output dejong-neon.png
```

![Pale blue ribbons shaped like a wave on dark navy](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/dejong-frost.webp)

```bash
mathscape dejong --theme frost --a 2.01 --b -2.53 --c 1.61 --d -0.33 --output dejong-frost.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--a`, `--b`, `--c`, `--d` | The speed of the four waves, from -10 to 10. Try values from 1.5 to 3, with or without a minus. Values near 0 often give only a few dots, and then you get an error message | `-2`, `-2`, `-1.2`, `2` |
| `--rotation` | Turns the shape counter-clockwise, in degrees | `0` |
| `--points` | Millions of points. More gives less grain but takes longer | `40` |

### Barnsley fern

Four simple rules move a point, and chance decides which rule comes next. Together, the points draw a fern. Each small leaf looks like the whole plant.

![Blue and green fern on dark teal](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/fern-aurora.webp)

```bash
mathscape fern --output fern-aurora.png
```

![Orange fern with a curled tip on near-black](https://raw.githubusercontent.com/msharara1998/mathscape/main/images/fern-ember.webp)

```bash
mathscape fern --theme ember --growth 0.9 --bend 0.12 --leaf-angle -20 --rotation -40 --output fern-ember.png
```

| Option | What it does | Default |
| --- | --- | --- |
| `--growth` | Size of each part of the plant compared to the one below, from 0.78 to 0.92. More gives more leaves | `0.85` |
| `--bend` | Bend of the stem, from -0.3 to 0.3. `0` is straight and `0.3` is a spiral. Below 0 it bends the other way | `0.04` |
| `--leaf-size` | Size of the leaves, from 0.6 to 1.5 | `1` |
| `--leaf-angle` | Turns the leaves towards the tip, from -60 to 60 degrees. Below 0 they spread out | `0` |
| `--right-leaf-height` | Where the right leaves start, from 0 to 1.6. At `1.6` the leaves sit in pairs | `0.44` |
| `--rotation` | Turns the fern counter-clockwise, in degrees. Use `0` for an upright fern on a phone | `-65` |
| `--points` | Millions of points. More gives less grain but takes longer | `40` |

## Options for all shapes

| Option | What it does | Default |
| --- | --- | --- |
| `--theme` | Colors: `classic`, `viridis`, `ember`, `frost`, `aurora`, `neon`, `moonlight` or `paper` | depends on the shape |
| `--resolution` | Ready-made size: `1k` (1920x1080), `2k` (2560x1440) or `4k` (3840x2160) | not set |
| `--width`, `--height` | Size in pixels. Use them instead of `--resolution` | `1920`, `1080` |
| `--format` | Image type: `png`, `jpg`, `jpeg` or `webp`. Without it, the ending of `--output` decides | `png` |
| `--output` | Name of the file. An existing file is replaced | name of the shape |
| `--scale` | Draws the picture this many times larger, then shrinks it. Higher gives smoother edges but takes longer | `2` |

For a phone, try `--width 1080 --height 2400`.

> **Important:** If a value starts with a minus and contains `j`, use an equals sign, as in `--c=-0.4+0.6j`.
> With a space, it is mistaken for another option.

## Use it in Python

Your own programs can use the same shapes. Install mathscape in your project with `uv add mathscape` or `pip install mathscape`. Then create a shape by name, with the options you know from the command line:

```python
from mathscape import THEMES, Canvas, create_shape

shape = create_shape("spirograph", ring=105, wheel=64, side="outside")
image = shape.render(Canvas(1920, 1080), THEMES["neon"])
image.save("spirograph.png")
```

Wrong names and values raise a `ValueError` with a short explanation.

`describe_shape("spirograph")` returns the description and all settings of a shape, with their ranges and defaults. The format is JSON Schema, which AI agents use to learn about a tool.

## How it works

Every command follows the same path. The shape does the math. A painter turns the math into a picture, in the colors of your theme.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/msharara1998/mathscape/main/docs/how-it-works-dark.svg">
  <img alt="Diagram: you type a command, mathscape reads the options and finds the shape. Fractals such as Julia and Newton give one value per pixel to the field painter. Paths and curves such as Lorenz and the spirograph give lines to the curve painter. Shapes such as Clifford and the fern give millions of points to the density painter. Your own shape can use any painter. Every path ends with a saved PNG, JPG or WebP file." src="https://raw.githubusercontent.com/msharara1998/mathscape/main/docs/how-it-works-light.svg" width="100%">
</picture>

## Learn more

The [wiki](https://github.com/msharara1998/mathscape/wiki) explains the ideas and the math behind the pictures. Its [gallery](https://github.com/msharara1998/mathscape/wiki/Gallery) shows the main forms of every shape.

## Add your own shape

A new shape needs one new file and two small changes in the registry, which is the list of shapes. The guide [Add your own shape](https://github.com/msharara1998/mathscape/blob/main/docs/add-a-shape.md) shows every step with a complete example.

To work on the code:

```bash
git clone https://github.com/msharara1998/mathscape.git
cd mathscape
uv run mathscape list
```

```
src/mathscape/
  cli.py        command line, built from the list of shapes
  factory.py    creates a shape from its name and settings
  schema.py     describes the settings for other programs
  registry.py   the list of shapes
  options.py    settings and the checks for their values
  shapes/       the math, one file for each shape, and their base classes
  painters/     turn the math into a picture
  themes.py     colors
  output.py     file types
```

Run these checks before you open a pull request:

```bash
uv run ruff format
uv run ruff check
uv run ty check
uv run pytest
```

## Release notes

### 0.2.0 (31 December 2026)

- **Eight new shapes:** Burning Ship, Newton fractal, Rössler attractor, Aizawa attractor, spirograph, harmonograph, De Jong attractor and Barnsley fern.
- **New options for the older shapes:** `--power` for Julia and Mandelbrot, `--z-start` for Mandelbrot, `--turn`, `--tilt` and `--time-step` for Lorenz, and `--rotation` for Clifford.
- **Python functions:** `create_shape` creates a shape by name, and `describe_shape` lists its settings. See [Use it in Python](#use-it-in-python).
- **Changed:** Clifford values that give only a few dots now stop with a short message.

### 0.1.1 (26 December 2026)

- mathscape also runs on Python 3.10 and 3.11. Before, it needed 3.12 or newer.
- It accepts older versions of numpy, matplotlib and pillow.

### 0.1.0 (26 December 2026)

- The first release, with four shapes: Julia set, Mandelbrot set, Lorenz attractor and Clifford attractor.
- Eight color themes, sizes up to 4K and more, and PNG, JPG and WebP files.

All versions are on the [releases page](https://github.com/msharara1998/mathscape/releases).

## License

Free to use, change and share under the [MIT License](https://github.com/msharara1998/mathscape/blob/main/LICENSE).
