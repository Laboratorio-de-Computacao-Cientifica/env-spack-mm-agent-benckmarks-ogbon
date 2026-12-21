"""Consolidacao idempotente dos resultados (secao 11 do memorial).

Le os JSON brutos de results/raw/, valida campos obrigatorios, separa
execucoes validas, calcula estatisticas, GFLOPS, speedup e eficiencia,
e grava CSV e JSON em results/consumidated.
"""
from __future__ import annotations

import csv
import json
import os
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any, Optional

from .statistics import flops, gflops, speedup, parallel_efficiency, summarize

REQUIRED_FIELDS = [
    "experiment_id", "run_id", "profile", "dimension", "dtype",
    "time_multiplication_seconds", "status",
]


def _iter_raw(raw_dir: str):
    for root, _, files in os.walk(raw_dir):
        for name in sorted(files):
            if name.endswith(".json") and not name.endswith(".metadata.json"):
                path = os.path.join(root, name)
                with open(path, encoding="utf-8") as fh:
                    yield path, json.load(fh)


def _is_valid(record: dict[str, Any]) -> tuple[bool, list[str]]:
    missing = [f for f in REQUIRED_FIELDS if record.get(f) in (None, "")]
    if record.get("status") != "ok":
        return False, missing + [f"status={record.get('status')}"]
    return not missing, missing


def load_records(raw_dir: str) -> tuple[list[dict], list[dict]]:
    """Separa execucoes validas x invalidas."""
    valid, invalid = [], []
    for path, rec in _iter_raw(raw_dir):
        if rec.get("warmup"):
            continue  # aquecimento nao entra nas estatisticas
        ok, problems = _is_valid(rec)
        rec = dict(rec)
        rec["_source"] = path
        rec["_problems"] = problems
        if ok:
            valid.append(rec)
        else:
            invalid.append(rec)
    return valid, invalid


def deduplicate(records: list[dict]) -> list[dict]:
    """Mantem uma execucao por run_id (ultima vence) para idempotencia."""
    by_key: dict[str, dict] = {}
    for rec in records:
        key = f"{rec.get('experiment_id')}|{rec.get('run_id')}"
        by_key[key] = rec
    return list(by_key.values())


def _write_csv(path: str, rows: list[dict], fields: list[str]) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def consolidate(raw_dir: str, out_dir: str) -> dict[str, Any]:
    """Consolida resultados brutos em CSV/JSON/estatisticas.

    Idempotente: reexecutar sobrescreve os arquivos consolidados sem
    tocar em results/raw/.
    """
    valid, invalid = load_records(raw_dir)
    valid = deduplicate(valid)

    # Enriquecer com FLOPs/GFLOPS
    for rec in valid:
        d = int(rec["dimension"])
        rec["flops"] = flops(d)
        rec["gflops"] = gflops(rec["flops"], rec["time_multiplication_seconds"])

    os.makedirs(out_dir, exist_ok=True)

    fields = [
        "experiment_id", "run_id", "cluster", "node", "job_id", "timestamp",
        "profile", "dimension", "dtype", "seed", "cpus", "gpus",
        "time_multiplication_seconds", "time_total_seconds", "flops", "gflops",
        "status", "repetition",
    ]
    _write_csv(os.path.join(out_dir, "consolidated_results.csv"), valid, fields)

    with open(os.path.join(out_dir, "consolidated_results.json"), "w", encoding="utf-8") as fh:
        json.dump(valid, fh, indent=2, ensure_ascii=False)

    # Estatisticas agrupadas por (profile, dimension, dtype)
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for rec in valid:
        key = (rec["profile"], rec["dimension"], rec["dtype"])
        groups[key].append(rec)

    stats_rows = []
    for (profile, dimension, dtype), items in sorted(groups.items(), key=lambda x: str(x[0])):
        times = [float(i["time_multiplication_seconds"]) for i in items]
        gfs = [float(i["gflops"]) for i in items]
        ts = summarize(times)
        gs = summarize(gfs)
        stats_rows.append({
            "profile": profile, "dimension": dimension, "dtype": dtype,
            "count": ts["count"],
            "time_mean": ts["mean"], "time_median": ts["median"],
            "time_stdev": ts["stdev"], "time_min": ts["min"], "time_max": ts["max"],
            "time_cv": ts["cv"],
            "gflops_mean": gs["mean"], "gflops_median": gs["median"],
            "gflops_stdev": gs["stdev"], "gflops_min": gs["min"],
            "gflops_max": gs["max"],
        })
    _write_csv(
        os.path.join(out_dir, "consolidated_statistics.csv"),
        stats_rows,
        list(stats_rows[0].keys()) if stats_rows else ["profile"],
    )

    # Numero de GPUs por perfil, obtido dos registros (nao do nome do perfil:
    # 'gpu-n' nao carrega o numero de dispositivos)
    gpus_by_profile: dict[str, int] = {}
    for rec in valid:
        prof = rec.get("profile")
        n = rec.get("gpus")
        if prof and isinstance(n, int) and n > 0:
            gpus_by_profile[prof] = max(gpus_by_profile.get(prof, 0), n)

    # Speedup / eficiencia por (dimension, dtype): cpu vs gpu-1 vs gpu-n
    by_dim: dict[tuple, dict[str, float]] = defaultdict(dict)
    for row in stats_rows:
        if row["time_mean"]:
            by_dim[(row["dimension"], row["dtype"])][row["profile"]] = row["time_mean"]
    perf_rows = []
    for (dimension, dtype), profs in sorted(by_dim.items(), key=lambda x: str(x[0])):
        cpu_t = profs.get("cpu")
        for profile, t in profs.items():
            if profile == "cpu":
                continue
            sp = speedup(cpu_t, t) if cpu_t else None
            n_gpus = gpus_by_profile.get(profile, 0)
            perf_rows.append({
                "dimension": dimension, "dtype": dtype, "profile": profile,
                "time_mean": t, "cpu_time_mean": cpu_t,
                "speedup_vs_cpu": sp,
                "parallel_efficiency": parallel_efficiency(sp, n_gpus),
            })
    _write_csv(
        os.path.join(out_dir, "consolidated_performance.csv"),
        perf_rows,
        list(perf_rows[0].keys()) if perf_rows else ["dimension"],
    )

    metadata = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "raw_dir": raw_dir,
        "valid_executions": len(valid),
        "invalid_executions": len(invalid),
        "invalid_problems": [
            {"source": r["_source"], "problems": r["_problems"]} for r in invalid
        ],
        "clusters": sorted({r.get("cluster") for r in valid if r.get("cluster")}),
    }
    with open(os.path.join(out_dir, "consolidated_metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(metadata, fh, indent=2, ensure_ascii=False)

    if len(metadata["clusters"]) > 1:
        metadata["cross_cluster_warning"] = (
            "Resultados de clusters diferentes nao devem ser comparados "
            "sem identificar hardware, software e recursos alocados."
        )
    return metadata
