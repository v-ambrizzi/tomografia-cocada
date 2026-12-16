"""Reproducible additive Gaussian perturbations for projection data."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class NoiseSample:
    """Clean measurements, the generated perturbation and their sum."""

    clean_measurements: FloatArray
    perturbation: FloatArray
    noisy_measurements: FloatArray
    relative_noise: float
    seed: int | None


def add_relative_gaussian_noise(
    measurements: NDArray[np.floating] | list[float] | tuple[float, ...],
    relative_noise: float,
    *,
    seed: int | None,
) -> NoiseSample:
    """Add Gaussian noise with a prescribed relative Euclidean norm.

    A standard-normal vector ``z`` is generated and normalized so that

        ||epsilon||_2 = relative_noise * ||measurements||_2,
        b_noisy = measurements + epsilon.

    Supplying the same seed and measurements reproduces the same realization.
    The returned perturbation is generated once and can be shared by several
    reconstruction methods to ensure a fair comparison.
    """
    clean = np.asarray(measurements, dtype=np.float64)
    if clean.ndim != 1 or clean.size == 0:
        raise ValueError("measurements must be a non-empty one-dimensional vector")
    if not np.isfinite(clean).all():
        raise ValueError("measurements must contain only finite values")
    if not np.isfinite(relative_noise) or relative_noise < 0:
        raise ValueError("relative_noise must be finite and non-negative")
    if seed is not None and (
        isinstance(seed, bool) or not isinstance(seed, (int, np.integer)) or seed < 0
    ):
        raise ValueError("seed must be a non-negative integer or None")

    clean = clean.copy()
    clean_norm = float(np.linalg.norm(clean))
    if relative_noise == 0.0 or clean_norm == 0.0:
        perturbation = np.zeros_like(clean)
    else:
        generator = np.random.default_rng(seed)
        direction = generator.standard_normal(clean.size)
        direction_norm = float(np.linalg.norm(direction))
        if direction_norm == 0.0:  # Defensive guard for the theoretically possible zero draw.
            raise RuntimeError("the random Gaussian direction has zero norm")
        perturbation = (relative_noise * clean_norm / direction_norm) * direction

    noisy = clean + perturbation
    return NoiseSample(
        clean_measurements=clean,
        perturbation=perturbation,
        noisy_measurements=noisy,
        relative_noise=float(relative_noise),
        seed=None if seed is None else int(seed),
    )
