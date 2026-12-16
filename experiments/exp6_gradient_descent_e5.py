"""EXP6: compare gradient-descent convergence with its eigenvalue prediction."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from tomo import build_ray_matrix, gradient_descent


def main() -> None:
    matrix = build_ray_matrix(2, ((0, 1), (1, 0))).astype(np.float64)
    true_image = np.array([2.0, 3.0, 2.0, 5.0])
    rhs = matrix @ true_image
    minimum_norm = np.array([1.5, 3.5, 2.5, 4.5])

    eigenvalues = np.linalg.eigvalsh(matrix.T @ matrix)
    positive = eigenvalues[eigenvalues > 1e-10]
    lambda_max = float(positive.max())
    alpha = 0.4
    theoretical_rate = float(np.max(np.abs(1.0 - alpha * positive)))

    convergent = gradient_descent(
        matrix,
        rhs,
        alpha=alpha,
        x0=np.zeros(4),
        tolerance=1e-12,
        max_iterations=1_000,
        store_iterates=True,
    )
    convergent_errors = [float(np.linalg.norm(x - minimum_norm)) for x in convergent.iterates]

    alpha_unstable = 0.6
    divergent = gradient_descent(
        matrix,
        rhs,
        alpha=alpha_unstable,
        x0=np.zeros(4),
        tolerance=1e-12,
        max_iterations=30,
        store_iterates=True,
    )
    divergent_errors = [float(np.linalg.norm(x - minimum_norm)) for x in divergent.iterates]

    report = "\n".join(
        [
            "EXP6 — Gradiente descendente e autovalores (referência E5)",
            f"eigenvalues(A.T @ A) = {np.array2string(eigenvalues, precision=10)}",
            f"lambda_max_positive = {lambda_max:.12f}",
            f"stable_alpha = {alpha:.6f}",
            f"stable_alpha_limit = {2.0 / lambda_max:.6f}",
            f"predicted_contraction_factor = {theoretical_rate:.12f}",
            f"stable_iterations = {convergent.iterations}",
            f"stable_converged = {convergent.converged}",
            f"stable_solution_error = {np.linalg.norm(convergent.x - minimum_norm):.12e}",
            f"stable_residual_norm = {convergent.residual_norm:.12e}",
            f"unstable_alpha = {alpha_unstable:.6f}",
            f"unstable_threshold = {2.0 / lambda_max:.6f}",
            f"unstable_iterations = {divergent.iterations}",
            f"unstable_converged = {divergent.converged}",
            f"unstable_final_error = {divergent_errors[-1]:.12e}",
            "\nNota: o autovalor zero produz mu=1 nas direções do núcleo; começando em x0=0, esse componente é nulo e o limite é x_min.",
        ]
    )
    print(report)
    Path("results").mkdir(exist_ok=True)
    Path("results/exp6_gradient_descent_e5.txt").write_text(report + "\n", encoding="utf-8")

    figure, axis = plt.subplots(figsize=(7, 4.5), constrained_layout=True)
    axis.semilogy(range(len(convergent_errors)), convergent_errors, label=f"alpha={alpha} (convergente)")
    axis.semilogy(range(len(divergent_errors)), divergent_errors, label=f"alpha={alpha_unstable} (instável)")
    axis.set_xlabel("Iteração")
    axis.set_ylabel("Erro ||x^k - x_min||₂")
    axis.set_title("Gradiente descendente: previsão espectral e comportamento")
    axis.grid(True, which="both", alpha=0.25)
    axis.legend()
    figure.savefig("results/exp6_gradient_descent_e5.png", dpi=180)
    plt.close(figure)


if __name__ == "__main__":
    main()
