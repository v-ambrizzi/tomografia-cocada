"""EXP2: projeções do boneco 5x5 do Caderno CoCADa."""

import numpy as np

from tomo.phantoms import stick_figure_5x5
from tomo.rays import build_ray_matrix, directions_for_order


def main() -> None:
    image = stick_figure_5x5()
    true_image = image.reshape(-1)

    print("Phantom binário 5x5 (Caderno CoCADa, p. 18):")
    print(image)
    print("\nOrdem das colunas: pixels em ordem row-major.")

    for k in (1, 2):
        directions = directions_for_order(k)
        matrix = build_ray_matrix(size=5, directions=directions)
        measurements = matrix @ true_image

        print(f"\nCaso k={k}")
        print(f"Direções ({len(directions)}): {directions}")
        print(f"Dimensão de A: {matrix.shape}")
        print(f"Número de medições: {measurements.size}")
        print("Vetor b = A @ x_true:")
        print(np.array2string(measurements, separator=", "))


if __name__ == "__main__":
    main()
