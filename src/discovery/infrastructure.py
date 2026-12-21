"""Diagnostico integrado da infraestrutura (Fase 1 do memorial).

Cobre hardware, software e Slurm, gerando o JSON consumido pelos relatorios.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Any, Optional

from .hardware import discover_hardware
from .software import discover_software


def _run(cmd: list[str], timeout: int = 20) -> str:
    """Executa comando com locale C para parsing estavel."""
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    env["LANG"] = "C"
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
        return (p.stdout or "").strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return ""


def _slurm_available() -> bool:
    return bool(_run(["sinfo", "-h"]) or _run(["scontrol", "--version"]))


def _sinfo_partitions() -> list[dict]:
    out = _run(["sinfo", "-o", "%P|%a|%l|%D|%c|%m|%G", "--noheader"])
    parts = []
    seen = set()
    for line in out.splitlines():
        cols = [c.strip() for c in line.split("|")]
        if len(cols) < 7:
            continue
        name = cols[0].rstrip("*")
        if name in seen:
            continue
        seen.add(name)
        parts.append({
            "name": name, "avail": cols[1], "timelimit": cols[2],
            "nodes": int(cols[3]) if cols[3].isdigit() else None,
            "cpus_per_node": int(cols[4]) if cols[4].isdigit() else None,
            "memory_per_node_mb": int(cols[5]) if cols[5].isdigit() else None,
            "gres": None if cols[6] == "(null)" else cols[6],
        })
    return parts


def _slurm_nodes() -> list[dict]:
    """Le scontrol show nodes, uma entrada por linha de NodeName."""
    out = _run(["scontrol", "show", "nodes"])
    nodes = []
    for block in re.split(r"(?=NodeName=)", out):
        if not block.startswith("NodeName="):
            continue
        name = re.match(r"NodeName=(\S+)", block)
        if not name:
            continue
        state = re.search(r"State=(\S+)", block)
        cputot = re.search(r"CPUTot=(\d+)", block)
        mem = re.search(r"RealMemory=(\d+)", block)
        gres = re.search(r"Gres=(\S+)", block)
        nodes.append({
            "name": name.group(1),
            "state": state.group(1) if state else None,
            "cpus": int(cputot.group(1)) if cputot else None,
            "memory_mb": int(mem.group(1)) if mem else None,
            "gres": None if (not gres or gres.group(1) == "(null)") else gres.group(1),
        })
    return nodes


def _slurm_info() -> dict:
    if not _slurm_available():
        return {"available": False}
    version = None
    out = _run(["scontrol", "--version"])
    m = re.search(r"(\d+\.\d+\.\d+[^\s]*)", out)
    if m:
        version = m.group(1)
    config = _run(["scontrol", "show", "config"])
    gres_types = re.search(r"GresTypes\s*=\s*(.+)", config)
    select = re.search(r"SelectType\s*=\s*(.+)", config)
    cluster = re.search(r"ClusterName\s*=\s*(\S+)", config)
    nodes = _slurm_nodes()
    return {
        "available": True,
        "version": version,
        "cluster": cluster.group(1) if cluster else None,
        "gres_types": gres_types.group(1).strip() if gres_types else None,
        "select_type": select.group(1).strip() if select else None,
        "partitions": _sinfo_partitions(),
        "nodes": nodes,
        "nodes_with_gpu": [n["name"] for n in nodes if n.get("gres")],
        "job_id": os.environ.get("SLURM_JOB_ID"),
        "job_partition": os.environ.get("SLURM_JOB_PARTITION"),
        "job_node": os.environ.get("SLURMD_NODENAME"),
    }


def diagnose(output_path: Optional[str] = None) -> dict[str, Any]:
    """Executa o diagnostico completo e retorna o dicionario.

    Se output_path for dado, grava o JSON la.
    """
    hw = discover_hardware()
    sw = discover_software()
    slurm = _slurm_info()
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "hardware": hw.to_dict(),
        "software": sw.to_dict(),
        "slurm": slurm,
    }
    if output_path:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, ensure_ascii=False)
    return report


def load_diagnosis(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)
