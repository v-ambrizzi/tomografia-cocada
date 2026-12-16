"""Tomografia algébrica para o trabalho de CoCADa."""

from .diagnostics import rank_lower_bound_mod2
from .phantoms import shepp_logan_64, stick_figure_5x5
from .rays import build_ray_matrix, build_sparse_ray_matrix, directions_for_order

__all__ = [
    "build_ray_matrix",
    "build_sparse_ray_matrix",
    "directions_for_order",
    "rank_lower_bound_mod2",
    "shepp_logan_64",
    "stick_figure_5x5",
]
