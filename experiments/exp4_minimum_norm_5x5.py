"""EXP4: reconstruct the 5x5 notebook phantom with few ray directions."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from tomo import build_ray_matrix, directions_for_order, minimum_norm_solution_qr, stick_figure_5x5


def main() -> None:
    true_image = stick_figure_5x5().astype(np.float64)
    matrix = build_ray_matrix(5, directions_for_order(1)).astype(np.float64)
    rhs = matrix @ true_image.ravel()
    reconstruction = minimum_norm_solution_qr(matrix, rhs).reshape(5, 5)
    difference = true_image - reconstruction

    residual_norm = float(np.linalg.norm(matrix @ reconstruction.ravel() - rhs))
    nullspace_residual = float(np.linalg.norm(matrix @ difference.ravel()))
    report = "\n".join(
        [
            "EXP4 — Reconstrução por norma mínima do phantom 5x5",
            f"A.shape = {matrix.shape}",
            "rank_reference = 21",
            "nullity_reference = 4",
            f"||A x_min - b||_2 = {residual_norm:.12e}",
            f"||A (x_true - x_min)||_2 = {nullspace_residual:.12e}",
            f"||x_true||_2 = {np.linalg.norm(true_image):.12f}",
            f"||x_min||_2 = {np.linalg.norm(reconstruction):.12f}",
            "\nImagem verdadeira:\n" + np.array2string(true_image, precision=4),
            "\nReconstrução de norma mínima:\n" + np.array2string(reconstruction, precision=6),
            "\nDiferença x_true - x_min (elemento do núcleo):\n" + np.array2string(difference, precision=6),
        ]
    )
    print(report)
    Path("results").mkdir(exist_ok=True)
    Path("results/exp4_minimum_norm_5x5.txt").write_text(report + "\n", encoding="utf-8")

    figure, axes = plt.subplots(1, 3, figsize=(12, 4), constrained_layout=True)
    axes[0].imshow(true_image, cmap="gray", vmin=0, vmax=1)
    axes[0].set_title("Imagem verdadeira")
    axes[1].imshow(reconstruction, cmap="gray", vmin=0, vmax=1)
    axes[1].set_title("Solução de norma mínima")
    limit = float(np.max(np.abs(difference)))
    axes[2].imshow(difference, cmap="coolwarm", vmin=-limit, vmax=limit)
    axes[2].set_title("Diferença (núcleo)")
    for axis in axes:
        axis.set_xticks([])
        axis.set_yticks([])
    figure.savefig("results/exp4_minimum_norm_5x5.png", dpi=180)
    plt.close(figure)


if __name__ == "__main__":
    main()
