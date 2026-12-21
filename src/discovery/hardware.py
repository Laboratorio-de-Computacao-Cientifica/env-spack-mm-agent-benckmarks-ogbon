"""Descoberta de hardware (CPU, memoria, GPU, armazenamento).

Somente comandos de leitura. Nada e presumido sobre o cluster.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from dataclasses import dataclass, field, asdict
from typing import Optional


def _run(cmd: list[str], timeout: int = 15) -> str:
    """Executa comando com locale C para parsing estavel (evita pt_BR)."""
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    env["LANG"] = "C"
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
        return (p.stdout or "").strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return ""


@dataclass
class Gpu:
    index: int
    model: str
    memory_mib: Optional[int] = None
    driver: Optional[str] = None
    compute_capability: Optional[str] = None
    uuid: Optional[str] = None


@dataclass
class Hardware:
    hostname: str = ""
    os_release: str = ""
    kernel: str = ""
    arch: str = ""
    cpu_model: str = ""
    sockets: int = 0
    cores_per_socket: int = 0
    threads_per_core: int = 0
    logical_cpus: int = 0
    numa_nodes: int = 0
    memory_mib: Optional[int] = None
    gpus: list[Gpu] = field(default_factory=list)
    storage: list[dict] = field(default_factory=list)
    slurm_cpus: Optional[int] = None
    slurm_memory_mb: Optional[int] = None

    def to_dict(self) -> dict:
        return asdict(self)


def discover_cpu() -> dict:
    out = _run(["lscpu"])
    info = {
        "cpu_model": "", "sockets": 0, "cores_per_socket": 0,
        "threads_per_core": 0, "logical_cpus": 0, "numa_nodes": 0,
    }
    if not out:
        return info
    patterns = {
        "cpu_model": r"Model name:\s*(.+)",
        "sockets": r"Socket\(s\):\s*(\d+)",
        "cores_per_socket": r"Core\(s\) per socket:\s*(\d+)",
        "threads_per_core": r"Thread\(s\) per core:\s*(\d+)",
        "logical_cpus": r"^CPU\(s\):\s*(\d+)",
        "numa_nodes": r"NUMA node\(s\):\s*(\d+)",
    }
    for key, pat in patterns.items():
        m = re.search(pat, out, re.MULTILINE)
        if m:
            info[key] = m.group(1).strip() if key == "cpu_model" else int(m.group(1))
    if not info["logical_cpus"]:
        n = _run(["nproc"])
        if n.isdigit():
            info["logical_cpus"] = int(n)
    return info


def discover_memory() -> Optional[int]:
    out = _run(["free", "-m"])
    m = re.search(r"^Mem:\s+(\d+)", out, re.MULTILINE)
    if m:
        return int(m.group(1))
    try:
        with open("/proc/meminfo", encoding="utf-8") as fh:
            m = re.search(r"MemTotal:\s*(\d+)\s*kB", fh.read())
        if m:
            return int(m.group(1)) // 1024
    except OSError:
        pass
    return None


def discover_gpus() -> list[Gpu]:
    if not shutil.which("nvidia-smi"):
        return []
    out = _run([
        "nvidia-smi",
        "--query-gpu=index,name,memory.total,driver_version,uuid",
        "--format=csv,noheader",
    ])
    gpus: list[Gpu] = []
    for line in out.splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 3:
            continue
        try:
            idx = int(parts[0])
        except ValueError:
            continue
        mem = re.search(r"(\d+)", parts[2])
        gpus.append(Gpu(
            index=idx,
            model=parts[1],
            memory_mib=int(mem.group(1)) if mem else None,
            driver=parts[3] if len(parts) > 3 else None,
            uuid=parts[4] if len(parts) > 4 else None,
        ))
    for gpu in gpus:
        cc = _run(["nvidia-smi", "-i", str(gpu.index), "--query-gpu=compute_cap", "--format=csv,noheader"])
        gpu.compute_capability = cc or None
    return gpus


def discover_storage() -> list[dict]:
    out = _run(["df", "-h"])
    mounts = []
    for line in out.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 6:
            mounts.append({
                "filesystem": parts[0], "size": parts[1], "used": parts[2],
                "avail": parts[3], "use_percent": parts[4], "mount": parts[5],
            })
    return mounts


def discover_hardware() -> Hardware:
    hw = Hardware()
    hw.hostname = _run(["hostname", "-f"]) or _run(["hostname"])
    try:
        with open("/etc/os-release", encoding="utf-8") as fh:
            m = re.search(r'PRETTY_NAME="(.+)"', fh.read())
        hw.os_release = m.group(1) if m else ""
    except OSError:
        pass
    hw.kernel = _run(["uname", "-r"])
    hw.arch = _run(["uname", "-m"])
    hw.__dict__.update(discover_cpu())
    hw.memory_mib = discover_memory()
    hw.gpus = discover_gpus()
    hw.storage = discover_storage()
    # Recursos concedidos pelo Slurm ao job atual
    cpus = os.environ.get("SLURM_CPUS_PER_TASK")
    hw.slurm_cpus = int(cpus) if (cpus or "").isdigit() else None
    mem = os.environ.get("SLURM_MEM_PER_NODE")
    hw.slurm_memory_mb = int(mem) if (mem or "").isdigit() else None
    return hw
