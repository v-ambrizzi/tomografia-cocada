"""Synthetic images used as known inputs in the tomography experiments."""

import numpy as np


def stick_figure_5x5() -> np.ndarray:
    """Return the binary 5x5 stick figure transcribed from the course notebook.

    Rows are ordered from top to bottom and columns from left to right.
    A value of one marks a filled pixel; zero marks an empty pixel.

    Returns:
        A fresh 5x5 integer array, so callers may modify it safely.
    """
    # Transcrição visual da grade binária do Caderno CoCADa, p. 18.
    return np.array(
        [
            [0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 1, 0, 0],
            [0, 1, 0, 1, 0],
        ],
        dtype=np.int64,
    )


def shepp_logan_64() -> np.ndarray:
    """Return the standard Shepp-Logan phantom resized to 64x64.

    The source phantom is provided by scikit-image. Resizing is performed
    with anti-aliasing, preserving its floating-point intensity range.
    """
    from skimage.data import shepp_logan_phantom
    from skimage.transform import resize

    original = shepp_logan_phantom()
    resized = resize(
        original,
        (64, 64),
        order=1,
        mode="reflect",
        anti_aliasing=True,
        preserve_range=True,
    )
    return np.asarray(resized, dtype=np.float64)

