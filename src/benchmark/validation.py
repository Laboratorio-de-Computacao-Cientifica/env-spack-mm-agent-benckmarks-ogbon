"""Validacao numerica independente (secao 6.3 do memorial).

Usa NumPy como referencia. Para dimensoes grandes, valida um subconjunto
de linhas/colunas de forma amostral, evitando manter duas copias completas.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import numpy as np


@dataclass
class ValidationResult:
    validated: bool
    max_absolute_error: float
    total_absolute_error: float
    max_relative_error: float
    tolerance: float
    method: str
    sample_size: Optional[int] = None
    status: str = "ok"


def validate_full(c, a, b, tolerance: float = 1e-3) -> ValidationResult:
    """Compara c com a multiplicacao de referencia de NumPy.

    A aprovacao e RELATIVA: max_abs <= tolerance * escala, onde a escala e
    a maior magnitude da referencia. Erro absoluto cresce com N e com a
    magnitude de A*B (float32 em N=8192 tem erro absoluto ~5e-3 e relativo
    ~1e-6, que e o criterio correto para a matriz densa).
    """
    reference = np.matmul(a, b)
    diff = np.abs(c.astype(np.float64) - reference.astype(np.float64))
    max_abs = float(diff.max())
    total_abs = float(diff.sum())
    scale = float(np.abs(reference).max()) or 1.0
    max_rel = max_abs / scale
    ok = max_rel <= tolerance
    return ValidationResult(
        validated=ok,
        max_absolute_error=max_abs,
        total_absolute_error=total_abs,
        max_relative_error=max_rel,
        tolerance=tolerance,
        method="full_numpy",
        status="ok" if ok else "failed",
    )


def validate_sampled(c, a, b, tolerance: float = 1e-3, rows: int = 8,
                     cols: int = 8, seed: int = 0) -> ValidationResult:
    """Valida um subconjunto de linhas x colunas.

    Recalcula apenas c[i, :] para linhas sorteadas, conforme a
    estrategia de validacao independente para dimensoes grandes.
    A aprovacao e relativa a magnitude dos valores da referencia.
    """
    n = a.shape[0]
    rng = np.random.default_rng(seed)
    row_idx = np.sort(rng.choice(n, size=min(rows, n), replace=False))
    col_idx = np.sort(rng.choice(n, size=min(cols, n), replace=False))
    max_abs = 0.0
    total_abs = 0.0
    scale = 0.0
    for i in row_idx:
        # Recalcula a linha i usando apenas a matriz B inteira
        ref_row = np.matmul(a[i:i + 1, :], b).astype(np.float64)
        got_row = c[i:i + 1, col_idx].astype(np.float64)
        diff = np.abs(got_row - ref_row[:, col_idx])
        max_abs = max(max_abs, float(diff.max()))
        total_abs += float(diff.sum())
        scale = max(scale, float(np.abs(ref_row[:, col_idx]).max()))
    scale = scale or 1.0
    max_rel = max_abs / scale
    ok = max_rel <= tolerance
    return ValidationResult(
        validated=ok,
        max_absolute_error=max_abs,
        total_absolute_error=total_abs,
        max_relative_error=max_rel,
        tolerance=tolerance,
        method=f"sampled_{len(row_idx)}x{len(col_idx)}",
        sample_size=len(row_idx),
        status="ok" if ok else "failed",
    )
