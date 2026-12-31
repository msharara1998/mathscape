"""Creating shapes from Python, and their description for other programs."""

import json

import numpy as np
import pytest

from mathscape import SHAPES, THEMES, Canvas, create_shape, describe_shape


def test_text_and_values_give_the_same_shape() -> None:
    """Settings can be text, as from a language model, or finished values."""
    from_text = create_shape("julia", c="-0.4 + 0.6i", power="3", zoom=None)
    assert from_text == create_shape("julia", c=-0.4 + 0.6j, power=3.0)


def test_created_shape_draws_a_picture() -> None:
    """A shape, a canvas and a theme are enough to get a picture."""
    image = create_shape("lorenz", turn=40, tilt=30).render(Canvas(160, 90), THEMES["frost"])
    assert image.size == (160, 90)
    assert np.asarray(image).std() > 2


@pytest.mark.parametrize(
    ("name", "settings", "message"),
    [
        ("circle", {}, "unknown shape 'circle'"),
        ("julia", {"rho": 28}, "no setting 'rho'"),
        ("julia", {"power": 2.5}, "power: 2.5 is not a whole number"),
        ("julia", {"power": True}, "power: True is not a whole number"),
        ("lorenz", {"time_step": 1}, "time_step: 1 is not from"),
        ("lorenz", {"rho": "nan"}, "rho: 'nan' is not a number"),
        ("clifford", {"a": [1]}, "is not a number"),
    ],
)
def test_wrong_settings_give_a_clear_error(
    name: str, settings: dict[str, object], message: str
) -> None:
    """The message names the setting, so that a program can correct it."""
    with pytest.raises(ValueError, match=message):
        create_shape(name, **settings)


@pytest.mark.parametrize("name", SHAPES)
def test_description_fits_the_factory(name: str) -> None:
    """The description survives JSON, and its default values are accepted."""
    description = json.loads(json.dumps(describe_shape(name), allow_nan=False))
    properties = description["parameters"]["properties"]
    defaults = {key: value["default"] for key, value in properties.items() if "default" in value}

    assert all(value["description"] for value in properties.values())
    assert create_shape(name, **defaults) == create_shape(name)


def test_description_of_an_unknown_shape() -> None:
    """The error lists the shapes that exist."""
    with pytest.raises(ValueError, match="choose one of: julia"):
        describe_shape("circle")
