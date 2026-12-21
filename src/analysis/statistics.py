"""Estatisticas de desempenho (secao 9.4 do memorial)."""
from __future__ import annotations

import math
from statistics import mean, median, stdev
from typing import Any, Optional


def flops(dimension: int) -> float:
    """Quantidade aproximada de operacoes: FLOPs = 2 * N^3."""
    return 2.0 * (dimension ** 3)


def gflops(flops_value: float, seconds: float) -> float:
    """Desempenho em GFLOP/s."""
    if not seconds or seconds <= 0:
        return 0.0
    return flops_value / (seconds * 1e9)


def speedup(cpu_time: float, gpu_time: float) -> Optional[float]:
    """Speedup = Tempo_CPU / Tempo_GPU."""
    if not gpu_time or gpu_time <= 0 or not cpu_time:
        return None
    return cpu_time / gpu_time


def parallel_efficiency(speedup_value: Optional[float], n_gpus: int) -> Optional[float]:
    """Eficiencia = Speedup / Numero_de_GPUs."""
    if speedup_value is None or not n_gpus or n_gpus <= 0:
        return None
    return speedup_value / n_gpus


def summarize(values: list[float]) -> dict[str, Optional[float]]:
    """Media, mediana, desvio padrao, minimo, maximo e coeficiente de variacao."""
    clean = [v for v in values if v is not None]
    if not clean:
        return {"count": 0, "mean": None, "median": None, "stdev": None,
                "min": None, "max": None, "cv": None}
    result: dict[str, Any] = {
        "count": len(clean),
        "mean": mean(clean),
        "median": median(clean),
        "min": min(clean),
        "max": max(clean),
        "stdev": stdev(clean) if len(clean) > 1 else 0.0,
    }
    result["cv"] = (result["stdev"] / result["mean"]) if result["mean"] else None
    return result
