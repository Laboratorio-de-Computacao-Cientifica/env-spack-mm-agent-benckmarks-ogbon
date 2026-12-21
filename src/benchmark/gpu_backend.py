"""Backend GPU de multiplicacao de matrizes densas.

Tenta CuPy (compativel com CUDA/cuBLAS); se ausente, o backend fica
indisponivel e NAO e apresentado como execucao GPU.

A multiplicacao ocorre no dispositivo via cublas (cupy.matmul); a
distribuicao/transferencia e feita explicitamente por este modulo.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Optional

import numpy as np

from .cpu_backend import MultiplicationResult


@dataclass
class GpuAvailability:
    available: bool
    backend: str
    reason: Optional[str] = None
    device_count: int = 0
    device_names: list[str] = None


def check_gpu_backend() -> GpuAvailability:
    """Verifica se ha backend GPU utilizavel (CuPy + dispositivos)."""
    try:
        import cupy  # type: ignore
    except Exception as exc:  # noqa: BLE001
        return GpuAvailability(False, "cupy", f"cupy indisponivel: {exc}")
    try:
        count = int(cupy.cuda.runtime.getDeviceCount())
    except Exception as exc:  # noqa: BLE001
        return GpuAvailability(False, "cupy", f"sem dispositivos CUDA: {exc}")
    if count == 0:
        return GpuAvailability(False, "cupy", "nenhum dispositivo CUDA visivel")
    names = []
    for i in range(count):
        try:
            props = cupy.cuda.runtime.getDeviceProperties(i)
            name = props.get("name", b"")
            names.append(name.decode() if isinstance(name, bytes) else str(name))
        except Exception:  # noqa: BLE001
            names.append(f"cuda:{i}")
    return GpuAvailability(True, "cupy", None, count, names)


def run_gpu(
    a: np.ndarray,
    b: np.ndarray,
    dtype: str,
    dimension: int,
    device: int = 0,
) -> MultiplicationResult:
    """Executa e cronometra a multiplicacao em GPU via CuPy.

    Separa explicitamente transferencia H2D, multiplicacao e D2H, mas
    cronometra apenas a multiplicacao como metrica comparavel.
    """
    import cupy as cp  # type: ignore

    with cp.cuda.Device(device):
        t_h2d = time.perf_counter()
        a_gpu = cp.asarray(a)
        b_gpu = cp.asarray(b)
        cp.cuda.Stream.null.synchronize()
        h2d = time.perf_counter() - t_h2d

        t0 = time.perf_counter()
        c_gpu = cp.matmul(a_gpu, b_gpu)
        cp.cuda.Stream.null.synchronize()
        elapsed = time.perf_counter() - t0

        t_d2h = time.perf_counter()
        _ = float(c_gpu[0, 0].get())
        d2h = time.perf_counter() - t_d2h

    flops = 2.0 * (dimension ** 3)
    gflops = flops / (elapsed * 1e9) if elapsed > 0 else 0.0
    return MultiplicationResult(
        elapsed_seconds=elapsed,
        operation="matmul",
        dimension=dimension,
        dtype=dtype,
        backend="gpu",
        flops=flops,
        gflops=gflops,
        device=f"cuda:{device}",
    )
