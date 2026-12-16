"""Tomografia algébrica para o trabalho de CoCADa."""

from .diagnostics import rank_lower_bound_mod2
from .noise import NoiseSample, add_relative_gaussian_noise
from .phantoms import shepp_logan_64, stick_figure_5x5
from .rays import build_ray_matrix, build_sparse_ray_matrix, directions_for_order
from .solvers import (
    IterativeResult,
    gauss_seidel_gram,
    gradient_descent,
    kaczmarz,
    least_squares_qr,
    minimum_norm_solution_qr,
)

__all__ = [
    "IterativeResult",
    "NoiseSample",
    "add_relative_gaussian_noise",
    "build_ray_matrix",
    "build_sparse_ray_matrix",
    "directions_for_order",
    "gauss_seidel_gram",
    "gradient_descent",
    "kaczmarz",
    "least_squares_qr",
    "minimum_norm_solution_qr",
    "rank_lower_bound_mod2",
    "shepp_logan_64",
    "stick_figure_5x5",
]
