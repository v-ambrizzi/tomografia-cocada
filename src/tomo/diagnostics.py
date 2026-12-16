"""Small diagnostics for the binary projection matrices used in the project."""

from __future__ import annotations

from scipy.sparse import issparse


def rank_lower_bound_mod2(matrix) -> int:
    """Return the rank of a binary sparse matrix over GF(2).

    The result is a *lower bound* for the rank over the real numbers. Every
    nonzero minor modulo 2 has an odd integer determinant and is therefore
    also nonzero over the reals. Equality with the number of columns proves
    full column rank; a smaller value does not, by itself, prove equality with
    the real rank.

    Rows are represented as Python integer bitsets, making elimination over
    GF(2) compact for the 64x64 reference matrices.
    """
    if not issparse(matrix):
        raise TypeError("matrix must be a SciPy sparse matrix")

    csr = matrix.tocsr()
    if csr.ndim != 2:
        raise ValueError("matrix must be two-dimensional")
    if csr.data.size and not ((csr.data == 0) | (csr.data == 1)).all():
        raise ValueError("matrix must contain only 0/1 entries")

    pivot_rows: dict[int, int] = {}
    for row_index in range(csr.shape[0]):
        bitset = 0
        start, end = csr.indptr[row_index], csr.indptr[row_index + 1]
        for column in csr.indices[start:end]:
            bitset |= 1 << int(column)

        while bitset:
            # Índice do bit 1 menos significativo, usado como pivô.
            pivot = (bitset & -bitset).bit_length() - 1
            previous = pivot_rows.get(pivot)
            if previous is None:
                pivot_rows[pivot] = bitset
                break
            bitset ^= previous

    return len(pivot_rows)
