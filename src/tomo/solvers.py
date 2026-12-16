"""Numerical solvers used in the small and medium tomography experiments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class IterativeResult:
    """Summary returned by an iterative method.

    ``iterates`` contains the initial vector followed by each completed
    iteration only when ``store_iterates=True`` was requested.
    """

    x: FloatArray
    iterations: int
    converged: bool
    residual_norm: float
    gradient_norm: float | None = None
    iterates: tuple[FloatArray, ...] = ()


def _dense_system(matrix: Any, rhs: Any) -> tuple[FloatArray, FloatArray]:
    """Validate and convert a small system to finite float64 arrays."""
    if hasattr(matrix, "tocsr"):
        raise TypeError("this QR/Gauss-Seidel routine expects a dense matrix")
    a = np.asarray(matrix, dtype=np.float64)
    b = np.asarray(rhs, dtype=np.float64)
    if a.ndim != 2:
        raise ValueError("matrix must be two-dimensional")
    if b.ndim != 1 or b.shape[0] != a.shape[0]:
        raise ValueError("rhs must be one-dimensional with one entry per row")
    if a.shape[0] == 0 or a.shape[1] == 0:
        raise ValueError("matrix dimensions must be nonzero")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("matrix and rhs must contain only finite values")
    return a, b


def _rank_tolerance(matrix: FloatArray, tolerance: float | None) -> float:
    if tolerance is not None:
        if not np.isfinite(tolerance) or tolerance <= 0:
            raise ValueError("rank_tolerance must be finite and positive")
        return float(tolerance)
    return float(
        np.finfo(np.float64).eps
        * max(matrix.shape)
        * max(1.0, np.linalg.norm(matrix, ord="fro"))
    )


def _mgs_columns(matrix: FloatArray, tolerance: float) -> tuple[FloatArray, FloatArray]:
    """Modified Gram-Schmidt with one reorthogonalization pass."""
    rows, columns = matrix.shape
    q = np.zeros((rows, columns), dtype=np.float64)
    r = np.zeros((columns, columns), dtype=np.float64)

    for j in range(columns):
        vector = matrix[:, j].copy()
        # A segunda passagem reduz a perda de ortogonalidade em problemas pequenos.
        for _ in range(2):
            for i in range(j):
                correction = float(np.dot(q[:, i], vector))
                r[i, j] += correction
                vector -= correction * q[:, i]
        diagonal = float(np.linalg.norm(vector))
        if diagonal <= tolerance:
            raise np.linalg.LinAlgError(
                "matrix does not have full column rank for this QR solve"
            )
        r[j, j] = diagonal
        q[:, j] = vector / diagonal

    return q, r


def _independent_row_indices(matrix: FloatArray, tolerance: float) -> list[int]:
    """Select a deterministic maximal independent subset of the rows."""
    orthonormal_rows: list[FloatArray] = []
    selected: list[int] = []

    for index, row in enumerate(matrix):
        vector = row.copy()
        for _ in range(2):
            for basis in orthonormal_rows:
                vector -= float(np.dot(basis, vector)) * basis
        length = float(np.linalg.norm(vector))
        if length > tolerance:
            orthonormal_rows.append(vector / length)
            selected.append(index)

    return selected


def _forward_substitution_lower(matrix: FloatArray, rhs: FloatArray) -> FloatArray:
    n = rhs.size
    solution = np.zeros(n, dtype=np.float64)
    for i in range(n):
        diagonal = matrix[i, i]
        if abs(diagonal) <= np.finfo(np.float64).tiny:
            raise np.linalg.LinAlgError("singular triangular system")
        solution[i] = (rhs[i] - np.dot(matrix[i, :i], solution[:i])) / diagonal
    return solution


def _back_substitution_upper(matrix: FloatArray, rhs: FloatArray) -> FloatArray:
    n = rhs.size
    solution = np.zeros(n, dtype=np.float64)
    for i in range(n - 1, -1, -1):
        diagonal = matrix[i, i]
        if abs(diagonal) <= np.finfo(np.float64).tiny:
            raise np.linalg.LinAlgError("singular triangular system")
        solution[i] = (
            rhs[i] - np.dot(matrix[i, i + 1 :], solution[i + 1 :])
        ) / diagonal
    return solution


def minimum_norm_solution_qr(
    matrix: Any,
    rhs: Any,
    *,
    rank_tolerance: float | None = None,
    consistency_tolerance: float = 1e-9,
) -> FloatArray:
    """Solve a consistent system with the minimum-Euclidean-norm solution.

    The routine selects linearly independent rows with modified
    Gram-Schmidt, factors ``A_independent.T = Q R``, and evaluates
    ``x_min = Q (R.T)^(-1) b_independent`` using forward substitution.
    It is intended for the small dense cases in the course experiments.
    """
    a, b = _dense_system(matrix, rhs)
    if not np.isfinite(consistency_tolerance) or consistency_tolerance <= 0:
        raise ValueError("consistency_tolerance must be finite and positive")

    tolerance = _rank_tolerance(a, rank_tolerance)
    independent = _independent_row_indices(a, tolerance)
    if not independent:
        if np.linalg.norm(b, ord=np.inf) <= consistency_tolerance:
            return np.zeros(a.shape[1], dtype=np.float64)
        raise ValueError("system is inconsistent: all rows are zero")

    reduced_a = a[independent, :]
    reduced_b = b[independent]
    q, r = _mgs_columns(reduced_a.T, tolerance)
    coordinates = _forward_substitution_lower(r.T, reduced_b)
    solution = q @ coordinates

    residual = a @ solution - b
    scale = max(
        1.0,
        float(np.linalg.norm(b, ord=np.inf)),
        float(np.linalg.norm(a, ord=np.inf) * np.linalg.norm(solution, ord=np.inf)),
    )
    if np.linalg.norm(residual, ord=np.inf) > consistency_tolerance * scale:
        raise ValueError("system is inconsistent; minimum-norm exact solve is not defined")
    return solution


def least_squares_qr(
    matrix: Any,
    rhs: Any,
    *,
    rank_tolerance: float | None = None,
) -> FloatArray:
    """Solve a full-column-rank least-squares problem with QR.

    Uses modified Gram-Schmidt on the columns of ``A`` and backward
    substitution in ``R x = Q.T b``. No library QR or linear solver is used.
    """
    a, b = _dense_system(matrix, rhs)
    if a.shape[0] < a.shape[1]:
        raise ValueError("least-squares QR requires at least as many rows as columns")
    tolerance = _rank_tolerance(a, rank_tolerance)
    q, r = _mgs_columns(a, tolerance)
    projected_rhs = q.T @ b
    return _back_substitution_upper(r, projected_rhs)


def gradient_descent(
    matrix: Any,
    rhs: Any,
    *,
    alpha: float,
    x0: Any | None = None,
    tolerance: float = 1e-10,
    max_iterations: int = 100_000,
    store_iterates: bool = False,
) -> IterativeResult:
    """Minimize ``0.5 * ||A x - b||_2**2`` by gradient descent.

    The update is ``x <- x - alpha * A.T @ (A @ x - b)``. The caller
    chooses ``alpha``; convergence of non-null components requires
    ``0 < alpha < 2 / lambda_max(A.T @ A)``. Starting from zero selects
    the minimum-norm least-squares solution for this quadratic problem.
    """
    from scipy.sparse import issparse

    a = matrix.tocsr() if issparse(matrix) else np.asarray(matrix, dtype=np.float64)
    b = np.asarray(rhs, dtype=np.float64)
    if getattr(a, "ndim", None) != 2 or b.ndim != 1 or b.size != a.shape[0]:
        raise ValueError("incompatible matrix and rhs dimensions")
    if not np.isfinite(b).all() or (not issparse(a) and not np.isfinite(a).all()):
        raise ValueError("matrix and rhs must contain only finite values")
    if not np.isfinite(alpha) or alpha <= 0:
        raise ValueError("alpha must be finite and positive")
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations <= 0:
        raise ValueError("max_iterations must be a positive integer")

    columns = a.shape[1]
    x = np.zeros(columns, dtype=np.float64) if x0 is None else np.asarray(x0, dtype=np.float64).copy()
    if x.ndim != 1 or x.size != columns or not np.isfinite(x).all():
        raise ValueError("x0 must be a finite vector with one entry per column")

    atb = np.asarray(a.T @ b, dtype=np.float64).reshape(-1)
    stopping_scale = max(1.0, float(np.linalg.norm(atb)))
    iterates: list[FloatArray] = [x.copy()] if store_iterates else []
    converged = False
    gradient_norm = float("inf")
    iterations = 0

    for iteration in range(1, max_iterations + 1):
        residual = np.asarray(a @ x, dtype=np.float64).reshape(-1) - b
        gradient = np.asarray(a.T @ residual, dtype=np.float64).reshape(-1)
        x -= alpha * gradient
        iterations = iteration
        if store_iterates:
            iterates.append(x.copy())

        residual = np.asarray(a @ x, dtype=np.float64).reshape(-1) - b
        gradient = np.asarray(a.T @ residual, dtype=np.float64).reshape(-1)
        gradient_norm = float(np.linalg.norm(gradient))
        if not np.isfinite(x).all() or not np.isfinite(gradient_norm):
            break
        if gradient_norm <= tolerance * stopping_scale:
            converged = True
            break

    final_residual = np.asarray(a @ x, dtype=np.float64).reshape(-1) - b
    return IterativeResult(
        x=x.copy(),
        iterations=iterations,
        converged=converged,
        residual_norm=float(np.linalg.norm(final_residual)),
        gradient_norm=gradient_norm,
        iterates=tuple(iterates),
    )


def gauss_seidel_gram(
    matrix: Any,
    rhs: Any,
    *,
    tolerance: float = 1e-10,
    max_sweeps: int = 100_000,
    store_iterates: bool = False,
) -> IterativeResult:
    """Apply Gauss-Seidel to ``(A A.T) y = b`` and return ``x = A.T y``.

    This routine is restricted to small, dense, exact and consistent systems.
    The induced update of ``x`` is the cyclic Kaczmarz row-projection update.
    ``A A.T`` may be singular when rows are redundant; the stopping test is
    therefore performed on the original residual ``A x - b``.
    """
    a, b = _dense_system(matrix, rhs)
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    if isinstance(max_sweeps, bool) or not isinstance(max_sweeps, int) or max_sweeps <= 0:
        raise ValueError("max_sweeps must be a positive integer")

    gram = a @ a.T
    diagonal = np.diag(gram)
    if np.any(diagonal <= 0):
        raise ValueError("every equation row must be nonzero")
    y = np.zeros(a.shape[0], dtype=np.float64)
    x = a.T @ y
    history: list[FloatArray] = [x.copy()] if store_iterates else []
    scale = max(1.0, float(np.linalg.norm(b)))
    converged = False
    residual_norm = float(np.linalg.norm(b))
    sweeps = 0

    for sweep in range(1, max_sweeps + 1):
        for i in range(a.shape[0]):
            lower = float(np.dot(gram[i, :i], y[:i]))
            upper = float(np.dot(gram[i, i + 1 :], y[i + 1 :]))
            y[i] = (b[i] - lower - upper) / diagonal[i]
        x = a.T @ y
        residual_norm = float(np.linalg.norm(a @ x - b))
        sweeps = sweep
        if store_iterates:
            history.append(x.copy())
        if residual_norm <= tolerance * scale:
            converged = True
            break

    return IterativeResult(
        x=np.asarray(x, dtype=np.float64),
        iterations=sweeps,
        converged=converged,
        residual_norm=residual_norm,
        iterates=tuple(history),
    )


def kaczmarz(
    matrix: Any,
    rhs: Any,
    *,
    tolerance: float = 1e-10,
    max_sweeps: int = 100_000,
    store_iterates: bool = False,
) -> IterativeResult:
    """Solve a small, consistent system by cyclic Kaczmarz row projections."""
    a, b = _dense_system(matrix, rhs)
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    if isinstance(max_sweeps, bool) or not isinstance(max_sweeps, int) or max_sweeps <= 0:
        raise ValueError("max_sweeps must be a positive integer")

    row_norms_squared = np.einsum("ij,ij->i", a, a)
    if np.any(row_norms_squared <= 0):
        raise ValueError("every equation row must be nonzero")

    x = np.zeros(a.shape[1], dtype=np.float64)
    history: list[FloatArray] = [x.copy()] if store_iterates else []
    scale = max(1.0, float(np.linalg.norm(b)))
    converged = False
    residual_norm = float(np.linalg.norm(b))
    sweeps = 0

    for sweep in range(1, max_sweeps + 1):
        for i, row in enumerate(a):
            x += ((b[i] - float(np.dot(row, x))) / row_norms_squared[i]) * row
        residual_norm = float(np.linalg.norm(a @ x - b))
        sweeps = sweep
        if store_iterates:
            history.append(x.copy())
        if residual_norm <= tolerance * scale:
            converged = True
            break

    return IterativeResult(
        x=x.copy(),
        iterations=sweeps,
        converged=converged,
        residual_norm=residual_norm,
        iterates=tuple(history),
    )
