"""Backend CPU de multiplicacao de matrizes densas."""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Optional

import numpy as np


@dataclass
class MultiplicationResult:
    """Resultado de uma multiplicacao cronometrada."""
    elapsed_seconds: float
    operation: str
    dimension: int
    dtype: str
    backend: str
    flops: float
    gflops: float
    device: str
    result_matrix: Optional[np.ndarray] = None


def multiply_cpu(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Multiplicacao densa em CPU via NumPy (BLAS subjacente)."""
    return np.matmul(a, b)


def run_cpu(a: np.ndarray, b: np.ndarray, dtype: str, dimension: int,
            keep_result: bool = False) -> MultiplicationResult:
    """Executa e cronometra uma multiplicacao em CPU."""
    t0 = time.perf_counter()
    c = multiply_cpu(a, b)
    elapsed = time.perf_counter() - t0
    flops = 2.0 * (dimension ** 3)
    gflops = flops / (elapsed * 1e9) if elapsed > 0 else 0.0
    # Forca materializacao antes de descartar para medir o custo real
    _ = float(c[0, 0])
    return MultiplicationResult(
        elapsed_seconds=elapsed,
        operation="matmul",
        dimension=dimension,
        dtype=dtype,
        backend="cpu",
        flops=flops,
        gflops=gflops,
        device="cpu",
        result_matrix=c if keep_result else None,
    )
