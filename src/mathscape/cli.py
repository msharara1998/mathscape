"""Command line interface, built from the registry of shapes."""

import argparse
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import TypeVar

from mathscape.canvas import Canvas
from mathscape.factory import create_shape
from mathscape.options import ValueType, WholeNumber, settings_of
from mathscape.output import FORMATS, check_size, resolve_output, save_image
from mathscape.registry import SHAPES
from mathscape.shapes.base import Shape
from mathscape.themes import THEMES

DEFAULT_WIDTH = 1920
DEFAULT_HEIGHT = 1080

RESOLUTIONS = {"1k": (1920, 1080), "2k": (2560, 1440), "4k": (3840, 2160)}

# An 8K picture at the default scale needs about 133 million pixels, which is
# already more than 1 GB of memory.
MAX_DRAW_PIXELS = 150_000_000

T = TypeVar("T")


def main(argv: Sequence[str] | None = None) -> None:
    """Run the command line tool.

    Args:
        argv: Arguments without the program name. Defaults to the command line.
    """
    parser, shape_parsers = build_parser()
    args = parser.parse_args(argv)
    if args.command == "list":
        print_shapes()
        return

    # Errors from here on show the usage of the chosen shape, not of the whole tool.
    parser = shape_parsers[args.command]
    try:
        canvas = make_canvas(args)
        output = resolve_output(args.output, args.format, args.command)
        check_size(output, canvas.width, canvas.height)
        names = [setting.name for setting in settings_of(SHAPES[args.command])]
        shape = create_shape(args.command, **{name: getattr(args, name) for name in names})
        image = shape.render(canvas, THEMES[args.theme])
    except ValueError as error:
        parser.error(str(error))
    try:
        save_image(image, output)
    except OSError as error:
        parser.error(f"cannot save {output}: {error.strerror or error}")
    print(f"Saved {output} ({canvas.width}x{canvas.height})")


def print_shapes() -> None:
    """Print the name and summary of every shape."""
    width = max(map(len, SHAPES))
    for name, shape in SHAPES.items():
        print(f"{name:<{width}}  {shape.summary}")


def make_canvas(args: argparse.Namespace) -> Canvas:
    """Decide the picture size from the preset, or from the width and height.

    Args:
        args: Parsed options.

    Returns:
        The canvas to draw on.

    Raises:
        ValueError: If a preset is combined with a width or height, or if the
            picture is too large.
    """
    if args.resolution is None:
        width, height = args.width or DEFAULT_WIDTH, args.height or DEFAULT_HEIGHT
    elif args.width or args.height:
        raise ValueError("use either --resolution or --width and --height, not both")
    else:
        width, height = RESOLUTIONS[args.resolution]

    canvas = Canvas(width, height, args.scale)
    if canvas.draw_width * canvas.draw_height > MAX_DRAW_PIXELS:
        raise ValueError("the picture is too large; use a smaller size or a lower --scale")
    return canvas


def build_parser() -> tuple[argparse.ArgumentParser, dict[str, argparse.ArgumentParser]]:
    """Build the parser, with one command for each registered shape.

    Returns:
        The main parser, and the parser of each shape by name.
    """
    parser = argparse.ArgumentParser(
        prog="mathscape", description="Create wallpapers from famous shapes in mathematics."
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="SHAPE")
    commands.add_parser("list", help="show all shapes")

    shape_parsers = {}
    for name, shape in SHAPES.items():
        shape_parser = commands.add_parser(
            name,
            help=shape.summary,
            description=f"{shape.summary}.",
            epilog="If a value starts with a minus, use an equals sign: --option=-0.4+0.6j",
        )
        _add_shape_options(shape_parser, shape)
        _add_picture_options(shape_parser, shape)
        shape_parsers[name] = shape_parser
    return parser, shape_parsers


def _argument_type(value_type: ValueType[T]) -> Callable[[str], T]:
    """Adapt a value type to argparse, which hides the message of a ValueError."""

    def convert(text: str) -> T:
        try:
            return value_type.convert(text)
        except ValueError as error:
            raise argparse.ArgumentTypeError(str(error)) from error

    return convert


def _add_shape_options(parser: argparse.ArgumentParser, shape: type[Shape]) -> None:
    """Turn the settings of a shape into options."""
    group = parser.add_argument_group("shape")
    for setting in settings_of(shape):
        help_text = setting.help_text
        if setting.default is not None:
            help_text += f" (default: {str(setting.default).strip('()')})"
        group.add_argument(
            f"--{setting.name.replace('_', '-')}",
            type=_argument_type(setting.value_type),
            default=setting.default,
            metavar="VALUE",
            help=help_text,
        )


def _add_picture_options(parser: argparse.ArgumentParser, shape: type[Shape]) -> None:
    """Add the options that all shapes share."""
    group = parser.add_argument_group("picture")
    group.add_argument(
        "--theme",
        choices=THEMES,
        default=shape.default_theme,
        help=f"colors (default: {shape.default_theme})",
    )
    sizes = ", ".join(f"{name} is {w}x{h}" for name, (w, h) in RESOLUTIONS.items())
    group.add_argument(
        "--resolution", type=str.lower, choices=RESOLUTIONS, help=f"ready-made size: {sizes}"
    )
    for side, default in (("width", DEFAULT_WIDTH), ("height", DEFAULT_HEIGHT)):
        group.add_argument(
            f"--{side}",
            type=_argument_type(WholeNumber(100, 16_384)),
            metavar="PIXELS",
            help=f"{side}, instead of --resolution (default: {default})",
        )
    group.add_argument(
        "--scale",
        type=_argument_type(WholeNumber(1, 8)),
        default=2,
        metavar="TIMES",
        help="draw larger, then shrink; higher is smoother but slower (default: 2)",
    )
    group.add_argument(
        "--output",
        type=Path,
        metavar="FILE",
        help=f"file to write; an existing file is replaced (default: {shape.name}.png)",
    )
    group.add_argument(
        "--format",
        type=str.lower,
        choices=FORMATS,
        help="image type (default: the ending of --output, or png)",
    )
