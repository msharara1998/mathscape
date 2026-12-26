"""Command line options that all shapes share."""

from pathlib import Path

import pytest
from PIL import Image

from mathscape.cli import RESOLUTIONS, build_parser, main, make_canvas
from mathscape.registry import SHAPES

SMALL = ["--width", "160", "--height", "100", "--scale", "1"]


def test_list_shows_every_shape(capsys: pytest.CaptureFixture[str]) -> None:
    """``mathscape list`` names all shapes."""
    main(["list"])
    printed = capsys.readouterr().out
    assert all(name in printed for name in SHAPES)


@pytest.mark.parametrize("preset", RESOLUTIONS)
def test_resolution_presets(preset: str) -> None:
    """A preset sets the width and height."""
    parser, _ = build_parser()
    canvas = make_canvas(parser.parse_args(["julia", "--resolution", preset]))
    assert (canvas.width, canvas.height) == RESOLUTIONS[preset]


@pytest.mark.parametrize(
    ("arguments", "file_name", "file_type"),
    [
        ([], "julia.png", "PNG"),
        (["--format", "jpg"], "julia.jpg", "JPEG"),
        (["--format", "jpeg"], "julia.jpeg", "JPEG"),
        (["--output", "new/a.webp"], "new/a.webp", "WEBP"),
        (["--output", "b", "--format", "webp"], "b.webp", "WEBP"),
    ],
)
def test_file_types(
    arguments: list[str],
    file_name: str,
    file_type: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The file gets the right name and type."""
    monkeypatch.chdir(tmp_path)
    main(["julia", *SMALL, *arguments])
    assert Image.open(tmp_path / file_name).format == file_type


@pytest.mark.parametrize(
    ("arguments", "message"),
    [
        (["unknown"], "invalid choice"),
        (["julia", "--rho", "28"], "unrecognized arguments"),
        (["julia", "--c=hello"], "not a complex number"),
        (["julia", "--c=3"], "too far from 0"),
        (["mandelbrot", "--zoom", "0"], "is not from"),
        (["lorenz", "--rho", "5"], "stop at a single point"),
        (["lorenz", "--sigma", "5000"], "fly off to infinity"),
        (["clifford", "--a", "0", "--b", "0"], "land on one spot"),
        (["julia", "--resolution", "4k", "--width", "200"], "not both"),
        (["julia", "--width", "16384", "--height", "16384"], "too large"),
        (["julia", "--output", "a.gif"], "must end in"),
        (["julia", "--output", "a.png", "--format", "webp"], "does not match"),
    ],
)
def test_wrong_input_gives_a_clear_error(
    arguments: list[str], message: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Wrong input ends with a short message, not with a traceback."""
    with pytest.raises(SystemExit) as stop:
        main(arguments)
    assert stop.value.code == 2
    assert message in capsys.readouterr().err
