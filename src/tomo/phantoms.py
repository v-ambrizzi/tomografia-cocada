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
