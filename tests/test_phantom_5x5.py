"""Reference checks for the 5x5 notebook phantom and its projections."""

import numpy as np

from tomo.phantoms import stick_figure_5x5
from tomo.rays import build_ray_matrix, directions_for_order


def test_stick_figure_matches_course_notebook() -> None:
    expected = np.array(
        [
            [0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 1, 0, 0],
            [0, 1, 0, 1, 0],
        ],
        dtype=np.int64,
    )

    image = stick_figure_5x5()
    np.testing.assert_array_equal(image, expected)
    assert image.shape == (5, 5)
    assert set(np.unique(image)) == {0, 1}


def test_order_k_directions_and_n5_reference_ranks() -> None:
    directions_k1 = directions_for_order(1)
    directions_k2 = directions_for_order(2)

    assert directions_k1 == ((1, 0), (-1, 1), (0, 1), (1, 1))
    assert directions_k2 == (
        (1, 0),
        (-2, 1),
        (-1, 1),
        (0, 1),
        (1, 1),
        (2, 1),
        (-1, 2),
        (1, 2),
    )

    image = stick_figure_5x5()
    true_image = image.reshape(-1)

    matrix_k1 = build_ray_matrix(size=5, directions=directions_k1)
    matrix_k2 = build_ray_matrix(size=5, directions=directions_k2)
    measurements_k1 = matrix_k1 @ true_image
    measurements_k2 = matrix_k2 @ true_image

    assert matrix_k1.shape == (28, 25)
    assert matrix_k2.shape == (80, 25)
    assert measurements_k1.shape == (28,)
    assert measurements_k2.shape == (80,)

    # NumPy é usado aqui como oráculo numérico, não no núcleo da implementação.
    assert np.linalg.matrix_rank(matrix_k1) == 21
    assert np.linalg.matrix_rank(matrix_k2) == 25
