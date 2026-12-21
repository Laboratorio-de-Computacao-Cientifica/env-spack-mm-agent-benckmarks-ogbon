"""Geracao de graficos (secao 14 do memorial)."""
from __future__ import annotations

import os
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def _require_matplotlib() -> bool:
    try:
        import matplotlib  # noqa: F401
        return True
    except Exception:  # noqa: BLE001
        return False


def _save(fig, path: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_execution_time(rows: list[dict], out_dir: str) -> str | None:
    """Tempo de execucao por dimensao (por perfil)."""
    if not rows:
        return None
    profiles = sorted({r["profile"] for r in rows})
    dims = sorted({int(r["dimension"]) for r in rows})
    fig, ax = plt.subplots(figsize=(8, 5))
    for prof in profiles:
        ys = [next((r["time_mean"] for r in rows
                    if r["profile"] == prof and int(r["dimension"]) == d), None)
              for d in dims]
        ax.plot(dims, ys, marker="o", label=prof)
    ax.set_xlabel("Dimensao N")
    ax.set_ylabel("Tempo medio (s)")
    ax.set_title("Tempo de execucao por dimensao")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    path = os.path.join(out_dir, "execution_time_comparison.png")
    _save(fig, path)
    return path


def plot_gflops(rows: list[dict], out_dir: str) -> str | None:
    """Desempenho GFLOPS por dimensao."""
    if not rows:
        return None
    profiles = sorted({r["profile"] for r in rows})
    dims = sorted({int(r["dimension"]) for r in rows})
    fig, ax = plt.subplots(figsize=(8, 5))
    for prof in profiles:
        ys = [next((r["gflops_mean"] for r in rows
                    if r["profile"] == prof and int(r["dimension"]) == d), None)
              for d in dims]
        ax.plot(dims, ys, marker="s", label=prof)
    ax.set_xlabel("Dimensao N")
    ax.set_ylabel("GFLOP/s")
    ax.set_title("Desempenho por dimensao")
    ax.set_xscale("log", base=2)
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    path = os.path.join(out_dir, "performance_gflops.png")
    _save(fig, path)
    return path


def plot_speedup(perf_rows: list[dict], out_dir: str) -> str | None:
    """Speedup em relacao a CPU."""
    if not perf_rows:
        return None
    profiles = sorted({r["profile"] for r in perf_rows})
    dims = sorted({int(r["dimension"]) for r in perf_rows})
    fig, ax = plt.subplots(figsize=(8, 5))
    for prof in profiles:
        ys = [next((r["speedup_vs_cpu"] for r in perf_rows
                    if r["profile"] == prof and int(r["dimension"]) == d), None)
              for d in dims]
        ax.plot(dims, ys, marker="^", label=prof)
    ax.set_xlabel("Dimensao N")
    ax.set_ylabel("Speedup vs CPU")
    ax.set_title("Speedup em relacao a CPU")
    ax.set_xscale("log", base=2)
    ax.axhline(1.0, color="gray", linestyle="--", linewidth=1)
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    path = os.path.join(out_dir, "speedup_comparison.png")
    _save(fig, path)
    return path


def plot_variability(rows: list[dict], out_dir: str) -> str | None:
    """Variabilidade entre execucoes (desvio padrao do tempo)."""
    if not rows:
        return None
    labels = [f"{r['profile']}-N{r['dimension']}" for r in rows]
    means = [r["time_mean"] for r in rows]
    stds = [r["time_stdev"] or 0.0 for r in rows]
    fig, ax = plt.subplots(figsize=(max(6, len(labels)), 5))
    ax.bar(labels, means, yerr=stds, capsize=3)
    ax.set_ylabel("Tempo medio (s)")
    ax.set_title("Variabilidade entre execucoes")
    ax.tick_params(axis="x", rotation=90)
    ax.grid(True, axis="y", alpha=0.3)
    path = os.path.join(out_dir, "execution_variability.png")
    _save(fig, path)
    return path


def plot_memory(rows: list[dict], out_dir: str) -> str | None:
    """Consumo de memoria por execucao, se registrado."""
    mem = [r.get("memory_mb") for r in rows if r.get("memory_mb")]
    if not mem:
        return None
    labels = [f"{r.get('profile')}-N{r.get('dimension')}" for r in rows if r.get("memory_mb")]
    fig, ax = plt.subplots(figsize=(max(6, len(labels)), 5))
    ax.bar(labels, mem)
    ax.set_ylabel("Memoria (MB)")
    ax.set_title("Consumo de memoria")
    ax.tick_params(axis="x", rotation=90)
    path = os.path.join(out_dir, "memory_consumption.png")
    _save(fig, path)
    return path


def plot_gpu_utilization(gpu_rows: list[dict], out_dir: str) -> str | None:
    """Utilizacao das GPUs, quando ha dados."""
    if not gpu_rows:
        return None
    labels = [f"gpu{r.get('index')}" for r in gpu_rows]
    util = [r.get("utilization_gpu_percent") or 0 for r in gpu_rows]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(labels, util)
    ax.set_ylabel("Utilizacao GPU (%)")
    ax.set_title("Utilizacao das GPUs")
    ax.set_ylim(0, 100)
    path = os.path.join(out_dir, "gpu_utilization.png")
    _save(fig, path)
    return path
