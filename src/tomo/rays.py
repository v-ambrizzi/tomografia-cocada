"""Construção de matrizes de projeção por retas discretas."""

from collections.abc import Iterable
from math import gcd
from numbers import Integral

import numpy as np


def build_ray_matrix(
    size: int,
    directions: Iterable[tuple[int, int]],
) -> np.ndarray:
    """Build the 0/1 projection matrix for an ``size x size`` image.

    Cada pixel ``(i, j)`` pertence, para uma direção ``(p, q)``, ao raio
    identificado pelo inteiro ``c = q*i - p*j``. Cada raio não vazio gera
    uma linha; as colunas seguem a ordem row-major dos pixels.

    Os raios de cada direção são ordenados pela primeira ocorrência do
    respectivo valor de ``c`` ao percorrer os pixels em ordem row-major.
    Essa escolha mantém, para ``(0, 1)`` e ``(1, 0)``, a ordem natural das
    linhas e colunas do exemplo 2x2 do exercício E5.

    Args:
        size: Número de linhas e colunas da imagem; deve ser inteiro positivo.
        directions: Direções inteiras coprimas ``(p, q)``, com ``q >= 0``.
            Para ``q == 0``, a convenção é ``p == 1``.

    Returns:
        Matriz densa de inteiros, com uma linha por raio e uma coluna por
        pixel. Os coeficientes são exclusivamente 0 ou 1.

    Raises:
        TypeError: Se ``size`` ou uma componente da direção não for inteira.
        ValueError: Se ``size`` não for positivo, se não houver direções ou
            se alguma direção não respeitar as convenções especificadas.
    """
    if isinstance(size, bool) or not isinstance(size, Integral):
        raise TypeError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")

    direction_list = tuple(directions)
    if not direction_list:
        raise ValueError("at least one direction is required")

    all_rows: list[np.ndarray] = []
    pixel_count = int(size) * int(size)

    for direction in direction_list:
        if len(direction) != 2:
            raise ValueError("each direction must contain exactly (p, q)")

        p, q = direction
        if (
            isinstance(p, bool)
            or isinstance(q, bool)
            or not isinstance(p, Integral)
            or not isinstance(q, Integral)
        ):
            raise TypeError("direction components must be integers")

        p, q = int(p), int(q)
        if q < 0:
            raise ValueError("q must be nonnegative")
        if p == 0 and q == 0:
            raise ValueError("(p, q) cannot be (0, 0)")
        if q == 0 and p != 1:
            raise ValueError("when q is zero, p must be one")
        if gcd(abs(p), q) != 1:
            raise ValueError("direction components must be coprime")

        # O dicionário preserva a ordem da primeira ocorrência de cada raio.
        ray_rows: dict[int, np.ndarray] = {}
        for i in range(int(size)):
            for j in range(int(size)):
                c = q * i - p * j
                if c not in ray_rows:
                    ray_rows[c] = np.zeros(pixel_count, dtype=np.int64)
                ray_rows[c][i * int(size) + j] = 1

        all_rows.extend(ray_rows.values())

    return np.vstack(all_rows)



def directions_for_order(k: int) -> tuple[tuple[int, int], ...]:
    """Return all primitive directions in the project's order-``k`` set.

    The set contains ``(1, 0)`` and every integer pair ``(p, q)`` satisfying
    ``|p| <= k``, ``1 <= q <= k`` and ``gcd(|p|, q) == 1``.

    Args:
        k: Positive integer that bounds the absolute direction components.

    Returns:
        Directions in deterministic order: ``(1, 0)`` first, followed by
        increasing ``q`` and then increasing ``p``.

    Raises:
        TypeError: If ``k`` is not an integer.
        ValueError: If ``k`` is not positive.
    """
    if isinstance(k, bool) or not isinstance(k, Integral):
        raise TypeError("k must be an integer")
    if k <= 0:
        raise ValueError("k must be positive")

    directions = [(1, 0)]
    for q in range(1, int(k) + 1):
        for p in range(-int(k), int(k) + 1):
            if gcd(abs(p), q) == 1:
                directions.append((p, q))

    return tuple(directions)


def build_sparse_ray_matrix(size: int, directions: Iterable[tuple[int, int]]):
    """Build the same 0/1 ray matrix as CSR without allocating a dense array.

    The ray grouping and row/column ordering are identical to
    :func:`build_ray_matrix`. SciPy is used only as the sparse storage format;
    the discrete-ray membership is computed by this project.

    Args:
        size: Number of rows and columns of the square image.
        directions: Coprime integer directions ``(p, q)`` with ``q >= 0``.

    Returns:
        A ``scipy.sparse.csr_matrix`` with one row per non-empty ray.
    """
    from scipy.sparse import coo_matrix

    if isinstance(size, bool) or not isinstance(size, Integral):
        raise TypeError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")

    direction_list = tuple(directions)
    if not direction_list:
        raise ValueError("at least one direction is required")

    row_indices: list[int] = []
    column_indices: list[int] = []
    next_row = 0

    for direction in direction_list:
        if len(direction) != 2:
            raise ValueError("each direction must contain exactly (p, q)")

        p, q = direction
        if (
            isinstance(p, bool)
            or isinstance(q, bool)
            or not isinstance(p, Integral)
            or not isinstance(q, Integral)
        ):
            raise TypeError("direction components must be integers")

        p, q = int(p), int(q)
        if q < 0:
            raise ValueError("q must be nonnegative")
        if p == 0 and q == 0:
            raise ValueError("(p, q) cannot be (0, 0)")
        if q == 0 and p != 1:
            raise ValueError("when q is zero, p must be one")
        if gcd(abs(p), q) != 1:
            raise ValueError("direction components must be coprime")

        # O dict preserva a ordem da primeira ocorrência do raio.
        ray_rows: dict[int, int] = {}
        for i in range(int(size)):
            for j in range(int(size)):
                c = q * i - p * j
                if c not in ray_rows:
                    ray_rows[c] = next_row
                    next_row += 1
                row_indices.append(ray_rows[c])
                column_indices.append(i * int(size) + j)

    values = np.ones(len(row_indices), dtype=np.int64)
    matrix = coo_matrix(
        (values, (row_indices, column_indices)),
        shape=(next_row, int(size) * int(size)),
        dtype=np.int64,
    )
    return matrix.tocsr()

