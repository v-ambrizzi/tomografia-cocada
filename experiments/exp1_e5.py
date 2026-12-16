"""EXP1: construção das projeções do exemplo 2x2 do exercício E5."""

import numpy as np

from tomo.rays import build_ray_matrix


def main() -> None:
    directions = ((0, 1), (1, 0))
    true_image = np.array([2, 3, 2, 5], dtype=np.int64)
    matrix = build_ray_matrix(size=2, directions=directions)
    measurements = matrix @ true_image

    print("Matriz de projeção A (linhas: h1, h2, v1, v2):")
    print(matrix)
    print("\nImagem de referência x_true:")
    print(true_image)
    print("\nMedições b = A @ x_true:")
    print(measurements)
    print("\nReferências matemáticas verificadas em tests/test_e5.py:")
    print("rank(A) = 3")
    print("N(A) = span{(1, -1, -1, 1)}")
    print("x_min = (1.5, 3.5, 2.5, 4.5)")


if __name__ == "__main__":
    main()
