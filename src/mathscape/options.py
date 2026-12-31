"""Settings of a shape, and the value types that check them.

A value type knows how to check one kind of value. It accepts text as well as
finished values, so the command line and Python code share the same checks.
"""

import math
import re
from abc import ABC, abstractmethod
from dataclasses import MISSING, dataclass, field, fields
from typing import Any, Generic, TypeVar

T = TypeVar("T")
T_co = TypeVar("T_co", covariant=True)


class ValueType(ABC, Generic[T_co]):
    """Interface of all value types."""

    @abstractmethod
    def convert(self, value: object) -> T_co:
        """Check a value and bring it into its final form.

        Args:
            value: Text that a user typed, or a value from Python or JSON.

        Returns:
            The checked value.

        Raises:
            ValueError: If the value is wrong. The message is shown to the user.
        """

    @abstractmethod
    def json_schema(self) -> dict[str, Any]:
        """Describe the allowed values.

        Returns:
            A JSON Schema, without title, description and default.
        """


@dataclass(frozen=True, slots=True)
class Number(ValueType[float]):
    """A finite number.

    Attributes:
        low: Smallest allowed value.
        high: Largest allowed value.
    """

    low: float = -math.inf
    high: float = math.inf

    def convert(self, value: object) -> float:
        """Check a number. See the base class."""
        number = _to_float(value)
        if not math.isfinite(number):
            raise ValueError(f"{value!r} is not a number")
        if not self.low <= number <= self.high:
            raise ValueError(f"{value!r} is not {self._describe_range()}")
        return number

    def json_schema(self) -> dict[str, Any]:
        """Describe the range. See the base class."""
        schema: dict[str, Any] = {"type": "number"}
        if math.isfinite(self.low):
            schema["minimum"] = self.low
        if math.isfinite(self.high):
            schema["maximum"] = self.high
        return schema

    def _describe_range(self) -> str:
        """Describe the range in words."""
        if self.high == math.inf:
            return f"{self.low:g} or more"
        if self.low == -math.inf:
            return f"{self.high:g} or less"
        return f"from {self.low:g} to {self.high:g}"


@dataclass(frozen=True, slots=True)
class WholeNumber(ValueType[int]):
    """A whole number.

    Attributes:
        low: Smallest allowed value.
        high: Largest allowed value.
    """

    low: int
    high: int

    def convert(self, value: object) -> int:
        """Check a whole number. See the base class."""
        number = _to_float(value)
        if not number.is_integer() or not self.low <= number <= self.high:
            raise ValueError(f"{value!r} is not a whole number from {self.low} to {self.high}")
        return int(number)

    def json_schema(self) -> dict[str, Any]:
        """Describe the range. See the base class."""
        return {"type": "integer", "minimum": self.low, "maximum": self.high}


@dataclass(frozen=True, slots=True)
class ComplexNumber(ValueType[complex]):
    """A complex number such as ``-0.4+0.6j`` or ``-0.4+0.6i``.

    Attributes:
        max_distance: Largest allowed distance from 0.
    """

    max_distance: float = math.inf

    def convert(self, value: object) -> complex:
        """Check a complex number. See the base class."""
        try:
            number = complex(re.sub(r"\s", "", str(value)).replace("i", "j"))
        except ValueError:
            number = complex(math.nan)
        if not math.isfinite(abs(number)):
            raise ValueError(f"{value!r} is not a complex number (write it like -0.4+0.6j)")
        if abs(number) > self.max_distance:
            raise ValueError(
                f"{value!r} is too far from 0 (the distance can be at most {self.max_distance:g})"
            )
        return number

    def json_schema(self) -> dict[str, Any]:
        """Describe the notation, because JSON has no complex numbers. See the base class."""
        return {"type": "string", "examples": ["-0.4+0.6j"]}


@dataclass(frozen=True, slots=True)
class Choice(ValueType[str]):
    """One word from a fixed list.

    Attributes:
        words: The allowed words.
    """

    words: tuple[str, ...]

    def convert(self, value: object) -> str:
        """Check a word. See the base class."""
        word = str(value).lower()
        if word not in self.words:
            raise ValueError(f"{value!r} is not one of: {', '.join(self.words)}")
        return word

    def json_schema(self) -> dict[str, Any]:
        """List the words. See the base class."""
        return {"type": "string", "enum": list(self.words)}


@dataclass(frozen=True, slots=True)
class Setting:
    """One setting of a shape.

    Attributes:
        name: Name of the dataclass field.
        default: Value to use when the setting is not given.
        help_text: Short description for users.
        value_type: Checks the values.
    """

    name: str
    default: Any
    help_text: str
    value_type: ValueType[Any]


def option(default: T, help_text: str, value_type: ValueType[T]) -> T:
    """Declare one setting as a field of a shape.

    The field ``start_angle`` becomes the command line option ``--start-angle``.

    Args:
        default: Value to use when the setting is not given.
        help_text: Short description for users.
        value_type: Checks the values.

    Returns:
        A dataclass field. The declared type is that of the value, so that type
        checkers see the field as it looks on a finished shape.
    """
    return field(default=default, metadata={"help_text": help_text, "value_type": value_type})


def settings_of(shape: type[Any]) -> tuple[Setting, ...]:
    """List the settings of a shape.

    Args:
        shape: Dataclass whose fields were made with ``option``.

    Returns:
        The settings, in the order of the fields.
    """
    return tuple(
        Setting(item.name, item.default, **item.metadata)
        for item in fields(shape)
        if item.default is not MISSING
    )


def _to_float(value: object) -> float:
    """Convert text or a number, with NaN for everything else."""
    if isinstance(value, bool) or not isinstance(value, str | int | float):
        return math.nan
    try:
        return float(value)
    except (ValueError, OverflowError):
        return math.nan
