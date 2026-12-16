"""EXP7: compare QR, gradient descent, Gauss-Seidel and Kaczmarz."""

from pathlib import Path
from time import perf_counter

import numpy as np

from tomo import (
    build_ray_matrix,
    build_sparse_ray_matrix,
    directions_for_order,
    gauss_seidel_gram,
    gradient_descent,
    kaczmarz,
    minimum_norm_solution_qr,
    stick_figure_5x5,
)


def timed_call(function):
    start = perf_counter()
    result = function()
    return result, perf_counter() - start


def main() -> None:
    directions = directions_for_order(1)
    matrix_sparse = build_sparse_ray_matrix(5, directions)
    matrix = matrix_sparse.toarray().astype(np.float64)
    true_image = stick_figure_5x5().ravel().astype(np.float64)
    rhs = matrix @ true_image

    # tr(A.T A)=||A||_F^2=nnz=100 limita lambda_max superiormente.
    # alpha=0.01 satisfaz 0 < alpha < 2/100 sem chamar uma rotina espectral.
    alpha = 0.01

    qr, qr_seconds = timed_call(lambda: minimum_norm_solution_qr(matrix, rhs))
    gd, gd_seconds = timed_call(
        lambda: gradient_descent(
            matrix_sparse,
            rhs,
            alpha=alpha,
            x0=np.zeros(matrix.shape[1]),
            tolerance=1e-9,
            max_iterations=20_000,
        )
    )
    gs, gs_seconds = timed_call(
        lambda: gauss_seidel_gram(matrix, rhs, tolerance=1e-10)
    )
    kz, kz_seconds = timed_call(lambda: kaczmarz(matrix, rhs, tolerance=1e-10))

    rows = [
        ("QR minimum norm", 1, qr_seconds, np.linalg.norm(matrix @ qr - rhs), 0.0),
        ("Gradient descent", gd.iterations, gd_seconds, gd.residual_norm, np.linalg.norm(gd.x - qr)),
        ("Gauss-Seidel on A A.T", gs.iterations, gs_seconds, gs.residual_norm, np.linalg.norm(gs.x - qr)),
        ("Kaczmarz", kz.iterations, kz_seconds, kz.residual_norm, np.linalg.norm(kz.x - qr)),
    ]

    csr_bytes = int(matrix_sparse.data.nbytes + matrix_sparse.indices.nbytes + matrix_sparse.indptr.nbytes)
    dense_bytes = int(matrix.nbytes)
    gram_bytes = int(matrix.shape[0] * matrix.shape[0] * np.dtype(np.float64).itemsize)
    report_lines = [
        "EXP7 — Comparação de métodos no phantom 5x5 (k=1)",
        f"A.shape = {matrix.shape}",
        f"A.nnz = {matrix_sparse.nnz}",
        f"alpha_GD = {alpha:.12f} (bound: lambda_max <= trace(A.T A) = {matrix_sparse.nnz})",
        f"CSR_storage_bytes = {csr_bytes}",
        f"dense_A_storage_bytes = {dense_bytes}",
        f"dense_AAT_storage_bytes_for_GS = {gram_bytes}",
        "",
        "method | sweeps_or_solves | seconds_machine_dependent | residual_norm | distance_to_QR",
    ]
    for name, iterations, seconds, residual, distance in rows:
        report_lines.append(
            f"{name} | {iterations} | {seconds:.8f} | {residual:.12e} | {distance:.12e}"
        )
    report_lines.extend(
        [
            "",
            f"||x_GS - x_Kaczmarz||_2 = {np.linalg.norm(gs.x - kz.x):.12e}",
            "Gauss-Seidel on A A.T and cyclic Kaczmarz use the same row order and initial vector x0=0.",
            "Execution times depend on the machine and are reported only as an observation, not as a universal benchmark.",
        ]
    )
    report = "\n".join(report_lines)
    print(report)
    Path("results").mkdir(exist_ok=True)
    Path("results/exp7_method_comparison_5x5.txt").write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
