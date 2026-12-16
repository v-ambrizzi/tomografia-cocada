"""Teste de referência do exercício E5 (grade 2x2)."""

import numpy as np

from tomo.rays import build_ray_matrix


def test_e5_projection_matrix_and_minimum_norm_reference() -> None:
    """A matriz reproduz as projeções horizontais e verticais do E5."""
    directions = ((0, 1), (1, 0))
    matrix = build_ray_matrix(size=2, directions=directions)

    expected_matrix = np.array(
        [
            [1, 1, 0, 0],  # h1: x1 + x2
            [0, 0, 1, 1],  # h2: x3 + x4
            [1, 0, 1, 0],  # v1: x1 + x3
            [0, 1, 0, 1],  # v2: x2 + x4
        ],
        dtype=np.int64,
    )
    true_image = np.array([2.0, 3.0, 2.0, 5.0])
    measurements = np.array([5.0, 7.0, 4.0, 8.0])
    null_vector = np.array([1.0, -1.0, -1.0, 1.0])
    minimum_norm_solution = np.array([1.5, 3.5, 2.5, 4.5])

    # Conferência estrutural da matriz e das medições do livro.
    np.testing.assert_array_equal(matrix, expected_matrix)
    np.testing.assert_array_equal(matrix @ true_image, measurements)
    assert np.linalg.matrix_rank(matrix) == 3

    # O vetor indicado gera o núcleo unidimensional do sistema.
    np.testing.assert_array_equal(matrix @ null_vector, np.zeros(4))

    # A solução de referência é consistente e ortogonal ao núcleo.
    # Como dim N(A)=1, isso caracteriza a solução de norma mínima.
    np.testing.assert_allclose(matrix @ minimum_norm_solution, measurements)
    np.testing.assert_allclose(np.dot(minimum_norm_solution, null_vector), 0.0)

    # A imagem verdadeira e a solução mínima diferem por um vetor do núcleo.
    np.testing.assert_allclose(true_image - minimum_norm_solution, 0.5 * null_vector)
