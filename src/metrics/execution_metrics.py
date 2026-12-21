"""Coleta de metricas de execucao, CPU e GPU (secao 9 do memorial)."""
from __future__ import annotations

import os
import shutil
import subprocess
import time
from dataclasses import dataclass, field, asdict
from typing import Any, Optional


def _run(cmd: list[str], timeout: int = 10) -> str:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return (p.stdout or "").strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return ""


def cpu_load_snapshot() -> dict[str, Optional[float]]:
    """Leitura instantanea de carga de CPU via /proc/loadavg."""
    try:
        with open("/proc/loadavg", encoding="utf-8") as fh:
            parts = fh.read().split()
        return {
            "load1": float(parts[0]) if parts else None,
            "load5": float(parts[1]) if len(parts) > 1 else None,
            "load15": float(parts[2]) if len(parts) > 2 else None,
        }
    except (OSError, ValueError, IndexError):
        return {"load1": None, "load5": None, "load15": None}


def memory_usage_mb() -> Optional[float]:
    """Leitura instantanea de memoria do processo (RSS) via /proc."""
    try:
        with open("/proc/self/status", encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("VmRSS:"):
                    kb = int(line.split()[1])
                    return kb / 1024.0
    except (OSError, ValueError, IndexError):
        pass
    return None


def gpu_metrics() -> list[dict[str, Any]]:
    """Leitura de utilizacao de GPU via nvidia-smi (quando disponivel)."""
    if not shutil.which("nvidia-smi"):
        return []
    out = _run([
        "nvidia-smi",
        "--query-gpu=index,name,utilization.gpu,utilization.memory,memory.used,memory.total,temperature.gpu,power.draw",
        "--format=csv,noheader,nounits",
    ])
    rows = []
    for line in out.splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 8:
            continue

        def _num(x):
            try:
                return float(x)
            except ValueError:
                return None

        rows.append({
            "index": int(parts[0]) if parts[0].isdigit() else None,
            "name": parts[1],
            "utilization_gpu_percent": _num(parts[2]),
            "utilization_memory_percent": _num(parts[3]),
            "memory_used_mb": _num(parts[4]),
            "memory_total_mb": _num(parts[5]),
            "temperature_c": _num(parts[6]),
            "power_draw_w": _num(parts[7]),
        })
    return rows


@dataclass
class ExecutionRecord:
    """Registro completo de uma execucao (secao 9.3)."""
    experiment_id: str
    run_id: str
    cluster: Optional[str]
    node: Optional[str]
    job_id: Optional[str]
    timestamp: str
    profile: str
    dimension: int
    dtype: str
    seed: int
    cpus: Optional[int]
    gpus: int
    gpu_devices: list[str] = field(default_factory=list)
    memory_mb: Optional[float] = None
    time_total_seconds: Optional[float] = None
    time_spark_seconds: Optional[float] = None
    time_multiplication_seconds: Optional[float] = None
    time_transfer_seconds: Optional[float] = None
    flops: Optional[float] = None
    gflops: Optional[float] = None
    status: str = "ok"
    messages: list[str] = field(default_factory=list)
    validation: dict[str, Any] = field(default_factory=dict)
    cpu_metrics: dict[str, Any] = field(default_factory=dict)
    gpu_metrics: list[dict[str, Any]] = field(default_factory=list)
    warmup: bool = False
    repetition: int = 0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime())
