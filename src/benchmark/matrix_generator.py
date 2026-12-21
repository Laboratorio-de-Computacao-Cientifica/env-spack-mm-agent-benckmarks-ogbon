"""Geracao de matrizes densas com semente controlada (secao 6.2 do memorial)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass
class MatrixSpec:
    """Descricao da matriz gerada."""
    dimension: int
    dtype: str
    seed: int
    method: str
    elements: int
    estimated_memory_mb: float
    data_id: str


def generate_matrix(n: int, dtype: str = "float32", seed: int = 42,
                    method: str = "uniform") -> tuple[np.ndarray, MatrixSpec]:
    """Gera uma matriz quadrada n x n reproducivel.

    Usa um gerador proprio por matriz para que a ordem de geracao nao
    altere o resultado.
    """
    np_dtype = np.float32 if dtype == "float32" else np.float64
    rng = np.random.default_rng(seed)
    if method == "uniform":
        matrix = rng.random((n, n), dtype=np_dtype)
    else:
        raise ValueError(f"metodo de geracao nao suportado: {method}")

    elements = n * n
    spec = MatrixSpec(
        dimension=n,
        dtype=dtype,
        seed=seed,
        method=method,
        elements=elements,
        estimated_memory_mb=elements * np.dtype(np_dtype).itemsize / (1024 ** 2),
        data_id=f"{method}-n{n}-{dtype}-s{seed}",
    )
    return matrix, spec


def generate_pair(n: int, dtype: str = "float32", seed: int = 42,
                  method: str = "uniform") -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """Gera o par (A, B) com sementes distintas e deterministicas."""
    a, spec_a = generate_matrix(n, dtype, seed, method)
    b, spec_b = generate_matrix(n, dtype, seed + 1, method)
    meta = {
        "dimension": n, "dtype": dtype, "seed": seed, "method": method,
        "elements": spec_a.elements,
        "estimated_memory_mb": spec_a.estimated_memory_mb * 2,
        "data_id": f"{spec_a.data_id}+{spec_b.data_id}",
    }
    return a, b, meta
