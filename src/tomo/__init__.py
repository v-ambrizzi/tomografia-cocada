"""Tomografia algébrica para o trabalho de CoCADa."""

from .phantoms import stick_figure_5x5
from .rays import build_ray_matrix, directions_for_order

__all__ = ["build_ray_matrix", "directions_for_order", "stick_figure_5x5"]
