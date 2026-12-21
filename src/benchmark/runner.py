"""Execucao do benchmark e gravacao dos resultados brutos (secao 10 do memorial)."""
from __future__ import annotations

import json
import os
import socket
import time
import uuid
from typing import Any, Optional

from . import cpu_backend, gpu_backend, validation
from .matrix_generator import generate_pair
from metrics import execution_metrics as em

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _cluster_name() -> Optional[str]:
    """Nome do cluster: variavel do Slurm ou scontrol (fallback None)."""
    name = os.environ.get("SLURM_CLUSTER_NAME") or os.environ.get("SLURM_CLUSTER")
    if name:
        return name
    try:
        import subprocess
        out = subprocess.run(["scontrol", "show", "config"], capture_output=True,
                            text=True, timeout=10).stdout
        for line in out.splitlines():
            if "ClusterName" in line and "=" in line:
                return line.split("=", 1)[1].strip()
    except Exception:  # noqa: BLE001
        pass
    return None


def _node_name() -> Optional[str]:
    """Nome do no: SLURMD_NODENAME | hostname do sistema."""
    return os.environ.get("SLURMD_NODENAME") or os.environ.get("HOSTNAME") or socket.gethostname()


def _write_json(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


def run_single(
    profile: str,
    dimension: int,
    dtype: str,
    seed: int,
    warmup: bool,
    repetition: int,
    n_gpus: int = 0,
    validate: bool = True,
    tolerance: float = 1e-3,
    max_validation_dim: int = 1024,
    out_root: str = "results/raw",
) -> dict[str, Any]:
    """Executa uma multiplicacao e registra o resultado bruto."""
    t_total0 = time.perf_counter()
    a, b, meta = generate_pair(dimension, dtype, seed)

    # Escolha do backend: GPU apenas quando solicitado e disponivel
    backend = "cpu"
    gpu_device = 0
    if profile.startswith("gpu"):
        avail = gpu_backend.check_gpu_backend()
        if avail.available:
            backend = "gpu"
        else:
            # Na composicao: registra que GPU nao estava disponivel
            rec = {
                "experiment_id": f"{profile}-N{dimension}-{dtype}",
                "run_id": str(uuid.uuid4()),
                "cluster": _cluster_name(),
                "node": _node_name(),
                "job_id": os.environ.get("SLURM_JOB_ID"),
                "timestamp": em.now_iso(),
                "profile": profile, "dimension": dimension, "dtype": dtype,
                "seed": seed, "cpus": None, "gpus": n_gpus,
                "gpu_devices": [], "memory_mb": em.memory_usage_mb(),
                "time_total_seconds": round(time.perf_counter() - t_total0, 6),
                "time_spark_seconds": None, "time_multiplication_seconds": None,
                "time_transfer_seconds": None, "flops": None, "gflops": None,
                "status": "gpu_unavailable",
                "messages": [avail.reason or "gpu indisponivel"],
                "validation": {}, "cpu_metrics": {},
                "gpu_metrics": [], "warmup": warmup, "repetition": repetition,
            }
            path = os.path.join(PROJECT_ROOT, out_root, profile, f"run-{rec['run_id']}.json")
            _write_json(path, rec)
            return rec

    if backend == "gpu":
        if n_gpus > 1:
            avail_multi = gpu_backend.check_gpu_backend()
            devices = list(range(min(n_gpus, avail_multi.device_count or 1)))
            result = gpu_backend.run_gpu_multi(a, b, dtype, dimension, devices)
        else:
            result = gpu_backend.run_gpu(a, b, dtype, dimension, device=gpu_device)
    else:
        result = cpu_backend.run_cpu(a, b, dtype, dimension, keep_result=validate)

    # Validacao: compara o resultado EFETIVO do backend com a referencia NumPy
    val_dict: dict[str, Any] = {}
    if validate and result.result_matrix is not None:
        try:
            if dimension <= max_validation_dim:
                vr = validation.validate_full(result.result_matrix, a, b, tolerance)
            else:
                vr = validation.validate_sampled(result.result_matrix, a, b,
                                                 tolerance=tolerance)
            val_dict = {
                "validated": vr.validated,
                "max_absolute_error": vr.max_absolute_error,
                "max_relative_error": vr.max_relative_error,
                "tolerance": vr.tolerance,
                "method": vr.method,
                "status": vr.status,
            }
        except Exception as exc:  # noqa: BLE001
            val_dict = {"validated": False, "status": f"error: {exc}"}

    rec: dict[str, Any] = {
        "experiment_id": f"{profile}-N{dimension}-{dtype}",
        "run_id": str(uuid.uuid4()),
        "cluster": _cluster_name(),
        "node": _node_name(),
        "job_id": os.environ.get("SLURM_JOB_ID"),
        "timestamp": em.now_iso(),
        "profile": profile, "dimension": dimension, "dtype": dtype,
        "seed": seed,
        "cpus": int(os.environ["SLURM_CPUS_PER_TASK"]) if os.environ.get("SLURM_CPUS_PER_TASK", "").isdigit() else None,
        "gpus": n_gpus if backend == "gpu" else 0,
        "gpu_devices": result.device.split(",") if backend == "gpu" else [],
        "memory_mb": em.memory_usage_mb(),
        "time_total_seconds": round(time.perf_counter() - t_total0, 6),
        "time_spark_seconds": None,
        "time_multiplication_seconds": round(result.elapsed_seconds, 9),
        "time_transfer_seconds": None,
        "flops": result.flops,
        "gflops": result.gflops,
        "status": "ok",
        "messages": [],
        "validation": val_dict,
        "cpu_metrics": em.cpu_load_snapshot(),
        "gpu_metrics": em.gpu_metrics() if backend == "gpu" else [],
        "warmup": warmup,
        "repetition": repetition,
        "backend": backend,
        "device": result.device,
        "matrix_meta": meta,
    }
    path = os.path.join(PROJECT_ROOT, out_root, profile, f"run-{rec['run_id']}.json")
    _write_json(path, rec)
    return rec


def run_profile(
    profile: str,
    dimensions: list[int],
    dtype: str,
    seed: int,
    warmup_runs: int,
    repetitions: int,
    n_gpus: int = 0,
    validate: bool = True,
    tolerance: float = 1e-3,
    max_validation_dim: int = 1024,
    out_root: str = "results/raw",
) -> list[dict[str, Any]]:
    """Executa o conjunto de dimensoes para um perfil."""
    results = []
    for dim in dimensions:
        for w in range(max(0, warmup_runs)):
            results.append(run_single(profile, dim, dtype, seed, True, w, n_gpus,
                                      validate, tolerance, max_validation_dim, out_root))
        for rep in range(max(1, repetitions)):
            results.append(run_single(profile, dim, dtype, seed, False, rep, n_gpus,
                                      validate, tolerance, max_validation_dim, out_root))
    return results
