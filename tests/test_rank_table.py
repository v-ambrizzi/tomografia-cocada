"""Reference checks for the N=64 cases in the project specification."""

import numpy as np

from tomo import (
    build_sparse_ray_matrix,
    directions_for_order,
    rank_lower_bound_mod2,
    shepp_logan_64,
)


def test_shepp_logan_phantom_is_64_by_64() -> None:
    phantom = shepp_logan_64()

    assert phantom.shape == (64, 64)
    assert phantom.dtype == np.float64
    assert np.isfinite(phantom).all()
    assert phantom.min() >= 0.0
    assert phantom.max() <= 1.0


def test_n64_k3_reference_matrix_and_rank_lower_bound() -> None:
    matrix = build_sparse_ray_matrix(64, directions_for_order(3))

    assert matrix.shape == (3410, 4096)
    assert matrix.nnz == 65_536

    # O posto numérico real de referência é 2727. O cálculo em GF(2)
    # fornece um limite inferior que coincide com esse valor observado.
    assert rank_lower_bound_mod2(matrix) == 2727
    assert 4096 - 2727 == 1369  # nulidade numérica de referência


def test_n64_k5_reference_matrix_has_full_column_rank() -> None:
    matrix = build_sparse_ray_matrix(64, directions_for_order(5))

    assert matrix.shape == (13_898, 4096)
    assert matrix.nnz == 163_840

    # Alcançar 4096 no limite inferior GF(2) prova posto-coluna completo
    # também sobre R; portanto, o núcleo real é trivial.
    assert rank_lower_bound_mod2(matrix) == 4096
