"""Create shapes by name, for the command line and for other programs."""

from mathscape.options import settings_of
from mathscape.registry import SHAPES
from mathscape.shapes.base import Shape


def create_shape(name: str, **settings: object) -> Shape:
    """Create a shape from its name and settings.

    Args:
        name: Key of ``mathscape.registry.SHAPES``, such as ``julia``.
        **settings: Values for the settings of the shape. Text is accepted too,
            such as ``c="-0.4+0.6j"``. Settings that are missing or None keep
            their default value.

    Returns:
        The shape, ready to render.

    Raises:
        ValueError: If the shape or a setting is unknown, or if a value is wrong.
    """
    if name not in SHAPES:
        raise ValueError(f"unknown shape {name!r}; choose one of: {', '.join(SHAPES)}")
    shape_type = SHAPES[name]
    known = {setting.name: setting for setting in settings_of(shape_type)}

    values = {}
    for key, value in settings.items():
        if key not in known:
            raise ValueError(f"{name} has no setting {key!r}; choose from: {', '.join(known)}")
        if value is None:
            continue
        try:
            values[key] = known[key].value_type.convert(value)
        except ValueError as error:
            raise ValueError(f"{key}: {error}") from error
    return shape_type(**values)
