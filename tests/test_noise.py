"""Tests for reproducible relative Gaussian measurement noise."""

import numpy as np
import pytest

from tomo import add_relative_gaussian_noise


def test_noise_has_the_requested_relative_norm_and_is_reproducible() -> None:
    measurements = np.array([3.0, -4.0, 12.0, 2.0])
    first = add_relative_gaussian_noise(measurements, 0.05, seed=20261216)
    second = add_relative_gaussian_noise(measurements, 0.05, seed=20261216)

    np.testing.assert_allclose(
        np.linalg.norm(first.perturbation),
        0.05 * np.linalg.norm(measurements),
        rtol=1e-14,
        atol=1e-14,
    )
    np.testing.assert_array_equal(first.perturbation, second.perturbation)
    np.testing.assert_array_equal(first.noisy_measurements, second.noisy_measurements)
    np.testing.assert_allclose(
        first.noisy_measurements,
        measurements + first.perturbation,
        atol=0.0,
    )


def test_zero_noise_returns_an_exact_copy() -> None:
    measurements = np.array([1.0, 2.0, 3.0])
    sample = add_relative_gaussian_noise(measurements, 0.0, seed=7)

    np.testing.assert_array_equal(sample.noisy_measurements, measurements)
    np.testing.assert_array_equal(sample.perturbation, np.zeros(3))
    assert sample.noisy_measurements is not measurements


def test_zero_measurements_remain_zero_for_positive_noise_level() -> None:
    sample = add_relative_gaussian_noise(np.zeros(4), 0.05, seed=7)

    np.testing.assert_array_equal(sample.perturbation, np.zeros(4))
    np.testing.assert_array_equal(sample.noisy_measurements, np.zeros(4))


@pytest.mark.parametrize("bad_level", [-0.01, np.nan, np.inf])
def test_invalid_noise_level_is_rejected(bad_level: float) -> None:
    with pytest.raises(ValueError):
        add_relative_gaussian_noise([1.0, 2.0], bad_level, seed=1)


@pytest.mark.parametrize("bad_measurements", [[], [[1.0, 2.0]], [1.0, np.nan]])
def test_invalid_measurements_are_rejected(bad_measurements: list) -> None:
    with pytest.raises(ValueError):
        add_relative_gaussian_noise(bad_measurements, 0.01, seed=1)


def test_negative_seed_is_rejected() -> None:
    with pytest.raises(ValueError):
        add_relative_gaussian_noise([1.0, 2.0], 0.01, seed=-1)


def test_noise_level_zero_preserves_exact_reconstruction_and_positive_noise_is_inconsistent() -> None:
    from tomo import (
        build_sparse_ray_matrix,
        directions_for_order,
        gradient_descent,
        least_squares_qr,
        stick_figure_5x5,
    )

    sparse_matrix = build_sparse_ray_matrix(5, directions_for_order(2)).astype(float)
    matrix = sparse_matrix.toarray()
    true_image = stick_figure_5x5().ravel().astype(float)
    clean = np.asarray(sparse_matrix @ true_image).reshape(-1)
    alpha = 1.0 / float(sparse_matrix.nnz)

    exact = add_relative_gaussian_noise(clean, 0.0, seed=20261216)
    exact_result = gradient_descent(
        sparse_matrix,
        exact.noisy_measurements,
        alpha=alpha,
        tolerance=1e-10,
        max_iterations=100_000,
    )
    assert exact_result.converged
    np.testing.assert_allclose(exact_result.x, true_image, atol=1e-8)

    noisy = add_relative_gaussian_noise(clean, 0.05, seed=20261216)
    qr_solution = least_squares_qr(matrix, noisy.noisy_measurements)
    gd_result = gradient_descent(
        sparse_matrix,
        noisy.noisy_measurements,
        alpha=alpha,
        tolerance=1e-10,
        max_iterations=100_000,
    )
    assert gd_result.converged
    least_squares_residual = np.linalg.norm(matrix @ qr_solution - noisy.noisy_measurements)
    assert least_squares_residual > 1e-6  # no exact solution for this realization
    np.testing.assert_allclose(gd_result.x, qr_solution, atol=1e-7)
