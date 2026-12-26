# mathscape

[![PyPI version](https://img.shields.io/pypi/v/mathscape?label=pypi)](https://pypi.org/project/mathscape/)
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

To get a newer version later, run `uv tool upgrade mathscape`. To remove it, run `uv tool uninstall mathscape`.
If you use pip and Python 3.10 or newer, `pip install mathscape` works too.

## Shapes

| Shape | Command | What it looks like |
| --- | --- | --- |
| [Julia set](#julia-set) | `mathscape julia` | Endless spirals |
| [Mandelbrot set](#mandelbrot-set) | `mathscape mandelbrot` | The most famous fractal, with new detail at every zoom |
| [Lorenz attractor](#lorenz-attractor) | `mathscape lorenz` | A butterfly made of thin lines |
| [Clifford attractor](#clifford-attractor) | `mathscape clifford` | Soft folds, like silk |

**Planned, not available yet:** Burning Ship, Newton fractal, Rössler attractor, Aizawa attractor, spirograph, harmonograph, De Jong attractor and Barnsley fern. The [plan](https://github.com/msharara1998/mathscape/wiki/Plan-for-new-shapes) has the details.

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
| `--iterations` | Level of detail. Use 500 or more when you zoom in | `50` |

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
| `--a`, `--b`, `--c`, `--d` | The four numbers in the rule. Try values from -2 to 2 | `-1.4`, `1.6`, `1`, `0.7` |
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

## How it works

Every command follows the same path. The shape does the math. A painter turns the math into a picture, in the colors of your theme.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/msharara1998/mathscape/main/docs/how-it-works-dark.svg">
  <img alt="Diagram: you type a command, mathscape reads the options and finds the shape. Julia and Mandelbrot give one value per pixel to the field painter. Lorenz gives lines to the curve painter. Clifford gives millions of points to the density painter. Your own shape can use any painter. Every path ends with a saved PNG, JPG or WebP file." src="https://raw.githubusercontent.com/msharara1998/mathscape/main/docs/how-it-works-light.svg" width="100%">
</picture>

## Learn more

The [wiki](https://github.com/msharara1998/mathscape/wiki) explains the ideas behind the pictures and lists the shapes that are planned.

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
  registry.py   the list of shapes
  shapes/       the math, one file for each shape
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

## License

Free to use, change and share under the [MIT License](https://github.com/msharara1998/mathscape/blob/main/LICENSE).
