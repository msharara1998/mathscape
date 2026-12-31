"""Small calculations that several shapes and painters share."""

import numpy as np

from mathscape.canvas import ComplexArray, FloatArray


def rotate(x: FloatArray, y: FloatArray, degrees: float) -> tuple[FloatArray, FloatArray]:
    """Rotate points counter-clockwise around the origin.

    Args:
        x: Horizontal positions.
        y: Vertical positions.
        degrees: Angle of the rotation.

    Returns:
        The new horizontal and vertical positions.
    """
    angle = np.radians(degrees)
    cos, sin = np.cos(angle), np.sin(angle)
    return x * cos - y * sin, x * sin + y * cos


def whole_power(z: ComplexArray, power: int) -> ComplexArray:
    """Raise complex numbers to a whole power.

    Repeated multiplication is much faster than ``**`` for complex arrays.

    Args:
        z: The numbers.
        power: The power, at least 1.

    Returns:
        ``z`` multiplied by itself, in the shape of ``z``.
    """
    result = z
    for _ in range(power - 1):
        result = result * z
    return result
