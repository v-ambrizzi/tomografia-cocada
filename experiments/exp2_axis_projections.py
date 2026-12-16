"""EXP2: horizontal/vertical projections and an invisible 2x2 ghost."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from tomo import build_sparse_ray_matrix, rank_lower_bound_mod2, shepp_logan_64


def main() -> None:
    size = 64
    directions = ((0, 1), (1, 0))
    matrix = build_sparse_ray_matrix(size, directions)
    phantom = shepp_logan_64()
    measurements = matrix @ phantom.ravel()

    # Fantasma local: soma zero em cada uma das duas linhas e colunas.
    row_indices, column_indices = np.indices((size, size))
    ghost = (-1.0) ** (row_indices + column_indices)
    ghost_measurements = matrix @ ghost.ravel()
    if np.any(ghost_measurements != 0.0):
        raise RuntimeError("the 2x2 checkerboard pattern is not invisible")

    rank = rank_lower_bound_mod2(matrix)
    if rank != 2 * size - 1:
        raise RuntimeError(f"unexpected GF(2) rank: {rank}")

    row_sums = measurements[:size]
    column_sums = measurements[size:]
    report = [
        "EXP2 — N=64, raios horizontais e verticais",
        f"A.shape = {matrix.shape}",
        f"A.nnz = {matrix.nnz}",
        f"rank_GF2 = {rank} (rank real = 2N-1 pela dependência entre as somas)",
        f"nullity = {size * size - rank}",
        f"max_abs(A @ ghost) = {np.max(np.abs(ghost_measurements)):.1f}",
        "ghost = tabuleiro alternado (+1/-1), com soma zero em cada linha e coluna",
    ]
    report_text = "\n".join(report) + "\n"
    print(report_text, end="")
    Path("results").mkdir(exist_ok=True)
    Path("results/exp2_axis_projections.txt").write_text(report_text, encoding="utf-8")

    figure, axes = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
    axes[0, 0].imshow(phantom, cmap="gray", vmin=0, vmax=1)
    axes[0, 0].set_title("Shepp–Logan 64×64")
    axes[0, 1].imshow(ghost, cmap="coolwarm", vmin=-1, vmax=1)
    axes[0, 1].set_title("Fantasma invisível (núcleo de A)")
    axes[1, 0].plot(np.arange(size), row_sums, marker=".", linewidth=1)
    axes[1, 0].set_title("Projeções horizontais")
    axes[1, 0].set_xlabel("Linha")
    axes[1, 1].plot(np.arange(size), column_sums, marker=".", linewidth=1)
    axes[1, 1].set_title("Projeções verticais")
    axes[1, 1].set_xlabel("Coluna")
    axes[0, 0].set_xticks([])
    axes[0, 0].set_yticks([])
    axes[0, 1].set_xticks([])
    axes[0, 1].set_yticks([])
    axes[1, 0].set_ylabel("Soma medida")
    axes[1, 1].set_ylabel("Soma medida")
    figure.savefig("results/exp2_axis_projections.png", dpi=160)
    plt.close(figure)


if __name__ == "__main__":
    main()
