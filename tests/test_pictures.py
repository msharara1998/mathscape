"""The pictures must not change when the code changes."""

from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from mathscape.cli import main
from mathscape.registry import SHAPES
from mathscape.shapes.point_shape import PointShape
from mathscape.themes import THEMES

REFERENCES = Path(__file__).parent / "references"
SMALL = ["--width", "320", "--height", "180"]


@pytest.mark.parametrize(
    ("reference", "arguments"),
    [
        ("julia-viridis", ["julia"]),
        ("julia-ember", ["julia", "--theme", "ember", "--c=-0.4+0.59j", "--zoom", "0.9"]),
        ("lorenz-classic", ["lorenz"]),
        ("mandelbrot-frost", ["mandelbrot"]),
        ("clifford-ember", ["clifford"]),
        (
            "lorenz-paper",
            ["lorenz", "--theme", "paper", "--rotation", "70", "--rho", "35", "--lines", "8"],
        ),
    ],
)
def test_picture_stays_the_same(reference: str, arguments: list[str], tmp_path: Path) -> None:
    """The picture matches the stored one."""
    output = tmp_path / "picture.png"
    main([*arguments, *SMALL, "--output", str(output)])

    actual = np.asarray(Image.open(output), dtype=int)
    expected = np.asarray(Image.open(REFERENCES / f"{reference}.png"), dtype=int)
    # Other processors may round a few pixels differently.
    changed = (np.abs(actual - expected) > 8).any(axis=-1)
    assert changed.mean() < 0.01


@pytest.mark.parametrize("shape", SHAPES)
@pytest.mark.parametrize("theme", THEMES)
def test_every_shape_works_with_every_theme(shape: str, theme: str, tmp_path: Path) -> None:
    """Each combination gives a picture of the right size that is not empty."""
    output = tmp_path / "picture.png"
    quick = ["--points", "1"] if issubclass(SHAPES[shape], PointShape) else []
    main([shape, "--theme", theme, *quick, *SMALL, "--output", str(output)])

    image = Image.open(output)
    assert image.size == (320, 180)
    assert np.asarray(image).std() > 2
