"""Adapter that describes shapes as JSON Schema, for programs such as AI agents."""

from typing import Any

from mathscape.options import Setting, settings_of
from mathscape.registry import SHAPES


def describe_shape(name: str) -> dict[str, Any]:
    """Describe a shape and its settings.

    The settings fit ``mathscape.factory.create_shape``.

    Args:
        name: Key of ``mathscape.registry.SHAPES``, such as ``julia``.

    Returns:
        The name, the description and the settings as a JSON Schema. The
        dictionary contains only values that JSON can store.

    Raises:
        ValueError: If the shape is unknown.
    """
    if name not in SHAPES:
        raise ValueError(f"unknown shape {name!r}; choose one of: {', '.join(SHAPES)}")
    shape = SHAPES[name]
    return {
        "name": name,
        "description": shape.summary,
        "parameters": {
            "type": "object",
            "properties": {setting.name: _describe(setting) for setting in settings_of(shape)},
            "additionalProperties": False,
        },
    }


def _describe(setting: Setting) -> dict[str, Any]:
    """Describe one setting. No setting is required, because all have defaults."""
    schema = {"description": setting.help_text, **setting.value_type.json_schema()}
    if setting.default is not None:
        is_complex = isinstance(setting.default, complex)
        schema["default"] = str(setting.default).strip("()") if is_complex else setting.default
    return schema
