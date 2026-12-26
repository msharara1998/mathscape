"""Options of a shape, and the checks for values that users type."""

import argparse
import math
from collections.abc import Callable
from dataclasses import field
from typing import TypeVar

T = TypeVar("T")


def option(default: T, help_text: str, parse: Callable[[str], T]) -> T:
    """Declare one command line option as a field of a shape.

    The field ``start_angle`` becomes the option ``--start-angle``.

    Args:
        default: Value to use when the option is not given.
        help_text: Short description for ``--help``.
        parse: Function that turns the typed text into a value. It raises
            ``argparse.ArgumentTypeError`` if the text is wrong.

    Returns:
        A dataclass field. The declared type is that of the value, so that type
        checkers see the field as it looks on a finished shape.
    """
    return field(default=default, metadata={"help": help_text, "parse": parse})


def number(low: float = -math.inf, high: float = math.inf) -> Callable[[str], float]:
    """Create a parser for finite numbers from low to high.

    Args:
        low: Smallest allowed value.
        high: Largest allowed value.

    Returns:
        A function for the ``parse`` argument of ``option``.
    """

    def parse(text: str) -> float:
        try:
            value = float(text)
        except ValueError:
            value = math.nan
        if not math.isfinite(value):
            raise argparse.ArgumentTypeError(f"{text!r} is not a number")
        if not low <= value <= high:
            raise argparse.ArgumentTypeError(f"{text!r} is not {_describe_range(low, high)}")
        return value

    return parse


def whole_number(low: int, high: int) -> Callable[[str], int]:
    """Create a parser for whole numbers from low to high.

    Args:
        low: Smallest allowed value.
        high: Largest allowed value.

    Returns:
        A function for the ``parse`` argument of ``option``.
    """

    def parse(text: str) -> int:
        try:
            value = int(text)
        except ValueError:
            value = None
        if value is None or not low <= value <= high:
            raise argparse.ArgumentTypeError(f"{text!r} is not a whole number from {low} to {high}")
        return value

    return parse


def complex_number(max_distance: float = math.inf) -> Callable[[str], complex]:
    """Create a parser for complex numbers such as ``-0.4+0.6j`` or ``-0.4+0.6i``.

    Args:
        max_distance: Largest allowed distance from 0.

    Returns:
        A function for the ``parse`` argument of ``option``.
    """

    def parse(text: str) -> complex:
        try:
            value = complex(text.replace(" ", "").replace("i", "j"))
        except ValueError:
            value = complex(math.nan)
        if not math.isfinite(abs(value)):
            raise argparse.ArgumentTypeError(
                f"{text!r} is not a complex number (write it like -0.4+0.6j)"
            )
        if abs(value) > max_distance:
            raise argparse.ArgumentTypeError(
                f"{text!r} is too far from 0 (the distance can be at most {max_distance:g})"
            )
        return value

    return parse


def _describe_range(low: float, high: float) -> str:
    """Describe a number range in words."""
    if high == math.inf:
        return f"{low:g} or more"
    if low == -math.inf:
        return f"{high:g} or less"
    return f"from {low:g} to {high:g}"
