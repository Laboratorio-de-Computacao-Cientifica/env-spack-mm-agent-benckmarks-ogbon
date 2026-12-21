"""Gerencia de integracao com Slurm (submissao e consulta, read-only quando possivel)."""
from __future__ import annotations

import os
import re
import subprocess
from typing import Optional


def _run(cmd: list[str], timeout: int = 20) -> tuple[int, str, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError) as exc:
        return -1, "", str(exc)


def job_context() -> dict[str, Optional[str]]:
    """Informacoes do job Slurm atual, se estiver em um."""
    return {
        "job_id": os.environ.get("SLURM_JOB_ID"),
        "job_name": os.environ.get("SLURM_JOB_NAME"),
        "job_partition": os.environ.get("SLURM_JOB_PARTITION"),
        "job_account": os.environ.get("SLURM_JOB_ACCOUNT"),
        "node": os.environ.get("SLURMD_NODENAME"),
    }


def submit_job(sbatch_path: str, extra_args: Optional[list[str]] = None) -> tuple[Optional[str], str]:
    """Submete um sbatch. Retorna (job_id, mensagem)."""
    cmd = ["sbatch"]
    if extra_args:
        cmd.extend(extra_args)
    cmd.append(sbatch_path)
    rc, out, err = _run(cmd)
    if rc != 0:
        return None, (err or out)
    m = re.search(r"Submitted batch job (\d+)", out)
    if m:
        return m.group(1), out
    return None, out


def job_status(job_id: str) -> Optional[str]:
    """Consulta state via sacct."""
    rc, out, _ = _run(["sacct", "-j", job_id, "-n", "-X", "-o", "State"])
    if rc != 0 or not out:
        return None
    return out.splitlines()[0].strip() or None
