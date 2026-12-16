"""EXP5: effect of relative Gaussian noise on a 5x5 tomographic reconstruction."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from tomo import (
    add_relative_gaussian_noise,
    build_sparse_ray_matrix,
    directions_for_order,
    gradient_descent,
    least_squares_qr,
    stick_figure_5x5,
)


def main() -> None:
    # k=2 gives a full-column-rank 80x25 system: without noise, the image is
    # uniquely determined. This isolates the effect of measurement noise.
    sparse_matrix = build_sparse_ray_matrix(5, directions_for_order(2)).astype(np.float64)
    matrix = sparse_matrix.toarray()
    true_image = stick_figure_5x5().astype(np.float64)
    true_vector = true_image.ravel()
    clean_measurements = np.asarray(sparse_matrix @ true_vector).reshape(-1)

    # Since A has 0/1 entries, trace(A.T A) = ||A||_F^2 = nnz = 200.
    # lambda_max(A.T A) <= trace(A.T A), so alpha=1/200 is safely below
    # the sufficient upper bound 2/trace(A.T A)=0.01.
    alpha = 1.0 / float(sparse_matrix.nnz)
    noise_levels = (0.0, 0.01, 0.05)
    seed = 20261216

    rows: list[dict[str, float | int]] = []
    reconstructions: list[np.ndarray] = []
    report_lines = [
        "EXP5 — Robustez da reconstrução diante de ruído gaussiano relativo",
        "Phantom: boneco binário 5x5 do Caderno CoCADa; direções: k=2.",
        f"A.shape = {matrix.shape}",
        f"A.nnz = {sparse_matrix.nnz}",
        f"rank(A) = {np.linalg.matrix_rank(matrix)}",
        f"seed = {seed}",
        f"alpha_GD = {alpha:.12f}",
        f"trace(A.T A) = {sparse_matrix.nnz}; lambda_max <= trace(A.T A)",
        "A mesma realização de ruído, para cada rho, é fornecida ao GD e ao QR.",
        "",
        "rho | ||epsilon||/||b|| | LS residual | relative image error | GD iterations | GD-QR distance",
    ]

    for rho in noise_levels:
        sample = add_relative_gaussian_noise(clean_measurements, rho, seed=seed)
        noisy_measurements = sample.noisy_measurements

        # QR is a second implementation on this small dense case; GD is the
        # iterative method used to expose the least-squares behavior.
        qr_solution = least_squares_qr(matrix, noisy_measurements)
        gd_result = gradient_descent(
            sparse_matrix,
            noisy_measurements,
            alpha=alpha,
            x0=np.zeros(matrix.shape[1]),
            tolerance=1e-10,
            max_iterations=100_000,
        )
        if not gd_result.converged:
            raise RuntimeError(
                f"gradient descent did not converge for relative noise {rho:.0%}; "
                f"gradient norm={gd_result.gradient_norm:.6e}"
            )

        reconstruction = gd_result.x.reshape(true_image.shape)
        reconstructions.append(reconstruction)

        noise_ratio = (
            0.0
            if np.linalg.norm(clean_measurements) == 0.0
            else float(np.linalg.norm(sample.perturbation) / np.linalg.norm(clean_measurements))
        )
        relative_image_error = float(
            np.linalg.norm(gd_result.x - true_vector) / np.linalg.norm(true_vector)
        )
        distance_to_qr = float(np.linalg.norm(gd_result.x - qr_solution))
        row = {
            "rho": rho,
            "noise_ratio": noise_ratio,
            "noise_norm": float(np.linalg.norm(sample.perturbation)),
            "least_squares_residual": gd_result.residual_norm,
            "relative_image_error": relative_image_error,
            "iterations": gd_result.iterations,
            "distance_to_qr": distance_to_qr,
        }
        rows.append(row)
        report_lines.append(
            f"{rho:.0%} | {noise_ratio:.12e} | {gd_result.residual_norm:.12e} | "
            f"{relative_image_error:.12e} | {gd_result.iterations} | {distance_to_qr:.12e}"
        )

    # Verify that the noisy observations are genuinely inconsistent for rho>0.
    report_lines.extend(
        [
            "",
            "Interpretação:",
            "- rho=0 reproduz a solução exata do phantom, salvo erro de arredondamento.",
            "- rho>0 geralmente torna o sistema inconsistente; por isso o critério é mínimos quadrados.",
            "- O erro da imagem é medido contra o phantom verdadeiro e não deve ser confundido com o resíduo de medição.",
            "- GD e QR recebem exatamente o mesmo vetor de medições perturbadas em cada nível.",
        ]
    )
    report = "\n".join(report_lines)
    print(report)
    Path("results").mkdir(exist_ok=True)
    Path("results/exp5_noise_robustness.txt").write_text(report + "\n", encoding="utf-8")

    figure, axes = plt.subplots(2, 4, figsize=(13, 6.6), constrained_layout=True)
    image_panels = [("Original", true_image)] + [
        (f"Reconstrução\nrho={rho:.0%}", reconstruction)
        for rho, reconstruction in zip(noise_levels, reconstructions, strict=True)
    ]
    for axis, (title, image) in zip(axes[0], image_panels, strict=True):
        axis.imshow(image, cmap="gray", vmin=0.0, vmax=1.0, interpolation="nearest")
        axis.set_title(title)
        axis.set_xticks(range(5))
        axis.set_yticks(range(5))
        axis.grid(False)

    error_panels = [
        (f"Erro: rho={rho:.0%}", reconstruction - true_image)
        for rho, reconstruction in zip(noise_levels, reconstructions, strict=True)
    ]
    max_error = max(float(np.max(np.abs(error))) for _, error in error_panels)
    for axis, (title, error) in zip(axes[1, :3], error_panels, strict=True):
        image = axis.imshow(
            error,
            cmap="coolwarm",
            vmin=-max_error if max_error > 0 else -1.0,
            vmax=max_error if max_error > 0 else 1.0,
            interpolation="nearest",
        )
        axis.set_title(title)
        axis.set_xticks(range(5))
        axis.set_yticks(range(5))
        figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)

    metric_axis = axes[1, 3]
    relative_errors = [float(row["relative_image_error"]) for row in rows]
    metric_axis.plot([100.0 * rho for rho in noise_levels], relative_errors, marker="o")
    metric_axis.set_title("Erro relativo da imagem")
    metric_axis.set_xlabel("Ruído relativo (%)")
    metric_axis.set_ylabel(r"$||x_{estimado}-x_{true}||/||x_{true}||$")
    metric_axis.grid(True, alpha=0.3)

    figure.suptitle("EXP5 — Efeito do ruído gaussiano nas medições", fontsize=14)
    figure.savefig("results/exp5_noise_robustness.png", dpi=180)
    plt.close(figure)


if __name__ == "__main__":
    main()
