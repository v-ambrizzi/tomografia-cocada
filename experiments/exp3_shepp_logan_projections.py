"""EXP3: adding ray directions increases rank and shrinks the nullspace."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from tomo import (
    build_sparse_ray_matrix,
    directions_for_order,
    rank_lower_bound_mod2,
    shepp_logan_64,
)

REFERENCE = {
    3: {"rows": 3410, "rank": 2727, "nullity": 1369, "nnz": 65_536},
    5: {"rows": 13_898, "rank": 4096, "nullity": 0, "nnz": 163_840},
}


def direction_group_lengths(size: int, directions: tuple[tuple[int, int], ...]) -> list[int]:
    """Count non-empty discrete rays for each direction, in matrix order."""
    lengths = []
    for p, q in directions:
        lengths.append(len({q * i - p * j for i in range(size) for j in range(size)}))
    return lengths


def plot_projection(ax, measurements: np.ndarray, lengths: list[int], title: str) -> None:
    ax.plot(np.arange(measurements.size), measurements, linewidth=0.55)
    boundary = 0
    for length in lengths[:-1]:
        boundary += length
        ax.axvline(boundary, linewidth=0.45, alpha=0.45)
    ax.set_title(title)
    ax.set_xlabel("Índice do raio (grupos separados por direção)")
    ax.set_ylabel("Soma medida")


def main() -> None:
    phantom = shepp_logan_64()
    results = []
    measurement_vectors = {}
    direction_lengths = {}

    for k in (3, 5):
        directions = directions_for_order(k)
        matrix = build_sparse_ray_matrix(64, directions)
        measurements = np.asarray(matrix @ phantom.ravel()).ravel()
        rank_gf2 = rank_lower_bound_mod2(matrix)
        reference = REFERENCE[k]

        if matrix.shape != (reference["rows"], 4096):
            raise RuntimeError(f"unexpected matrix dimensions for k={k}: {matrix.shape}")
        if matrix.nnz != reference["nnz"]:
            raise RuntimeError(f"unexpected number of nonzeros for k={k}: {matrix.nnz}")
        if rank_gf2 != reference["rank"]:
            raise RuntimeError(f"unexpected GF(2) rank lower bound for k={k}: {rank_gf2}")

        results.extend(
            [
                f"N=64, k={k}",
                f"directions = {len(directions)}",
                f"A.shape = {matrix.shape}",
                f"A.nnz = {matrix.nnz}",
                f"rank_GF2_lower_bound = {rank_gf2}",
                f"rank_real_reference = {reference['rank']}",
                f"nullity_real_reference = {reference['nullity']}",
                f"||b||_2 = {np.linalg.norm(measurements):.10f}",
                "",
            ]
        )
        measurement_vectors[k] = measurements
        direction_lengths[k] = direction_group_lengths(64, directions)

    report_text = "EXP3 — Shepp–Logan 64×64 e adição de direções\n" + "\n".join(results)
    print(report_text, end="\n")
    Path("results").mkdir(exist_ok=True)
    Path("results/exp3_rank_table.txt").write_text(report_text + "\n", encoding="utf-8")

    figure, axes = plt.subplots(1, 3, figsize=(17, 5.5), constrained_layout=True)
    axes[0].imshow(phantom, cmap="gray", vmin=0, vmax=1)
    axes[0].set_title("Phantom Shepp–Logan 64×64")
    axes[0].set_xticks([])
    axes[0].set_yticks([])
    plot_projection(
        axes[1], measurement_vectors[3], direction_lengths[3],
        "Medições — k=3\nposto ref. 2727; nulidade 1369",
    )
    plot_projection(
        axes[2], measurement_vectors[5], direction_lengths[5],
        "Medições — k=5\nposto completo 4096; nulidade 0",
    )
    figure.savefig("results/exp3_shepp_logan_projections.png", dpi=160)
    plt.close(figure)


if __name__ == "__main__":
    main()
