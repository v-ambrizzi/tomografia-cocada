"""Reference checks for the QR and iterative solvers in M4."""

import numpy as np

from tomo import (
    build_ray_matrix,
    directions_for_order,
    gauss_seidel_gram,
    gradient_descent,
    kaczmarz,
    least_squares_qr,
    minimum_norm_solution_qr,
    stick_figure_5x5,
)


def test_minimum_norm_qr_reproduces_the_e5_solution() -> None:
    matrix = build_ray_matrix(2, ((0, 1), (1, 0))).astype(np.float64)
    rhs = np.array([5.0, 7.0, 4.0, 8.0])
    expected = np.array([1.5, 3.5, 2.5, 4.5])

    solution = minimum_norm_solution_qr(matrix, rhs)

    np.testing.assert_allclose(solution, expected, atol=1e-12)
    np.testing.assert_allclose(matrix @ solution, rhs, atol=1e-12)


def test_qr_least_squares_solves_the_full_rank_n5_reference_case() -> None:
    matrix = build_ray_matrix(5, directions_for_order(2)).astype(np.float64)
    true_image = stick_figure_5x5().ravel().astype(np.float64)
    rhs = matrix @ true_image

    solution = least_squares_qr(matrix, rhs)

    np.testing.assert_allclose(solution, true_image, atol=1e-10)


def test_gradient_descent_from_zero_converges_to_the_e5_minimum_norm_solution() -> None:
    matrix = build_ray_matrix(2, ((0, 1), (1, 0))).astype(np.float64)
    rhs = np.array([5.0, 7.0, 4.0, 8.0])
    expected = np.array([1.5, 3.5, 2.5, 4.5])

    result = gradient_descent(
        matrix,
        rhs,
        alpha=0.4,
        tolerance=1e-12,
        max_iterations=1_000,
    )

    assert result.converged
    np.testing.assert_allclose(result.x, expected, atol=1e-9)


def test_gauss_seidel_gram_and_kaczmarz_agree_on_the_n5_exact_case() -> None:
    matrix = build_ray_matrix(5, directions_for_order(1)).astype(np.float64)
    true_image = stick_figure_5x5().ravel().astype(np.float64)
    rhs = matrix @ true_image

    qr_solution = minimum_norm_solution_qr(matrix, rhs)
    gs_result = gauss_seidel_gram(matrix, rhs, tolerance=1e-10)
    kaczmarz_result = kaczmarz(matrix, rhs, tolerance=1e-10)

    assert gs_result.converged
    assert kaczmarz_result.converged
    np.testing.assert_allclose(gs_result.x, kaczmarz_result.x, atol=1e-10)
    np.testing.assert_allclose(gs_result.x, qr_solution, atol=1e-9)
    assert gs_result.residual_norm <= 1e-9
