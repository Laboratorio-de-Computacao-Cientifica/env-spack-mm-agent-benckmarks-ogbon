#!/usr/bin/env python3
"""CLI do HPC Spark Matrix Benchmark (secao 15 do memorial).

Comandos: diagnose, validate-config, run, status, consolidate, report, test.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

import yaml

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(PROJECT_ROOT, "src")


def _load_yaml(name: str) -> dict[str, Any]:
    path = os.path.join(PROJECT_ROOT, "config", name)
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def cmd_diagnose(args: argparse.Namespace) -> int:
    """Executa o diagnostico e grava relatorio + JSON (secao 3.3)."""
    from discovery.infrastructure import diagnose
    from reports.infrastructure_report import write_infrastructure_report

    out_json = os.path.join(PROJECT_ROOT, "reports", "infrastructure", "infrastructure.json")
    data = diagnose(out_json)
    md = write_infrastructure_report(
        data, os.path.join(PROJECT_ROOT, "reports", "infrastructure", "infrastructure_report.md")
    )
    hw = data["hardware"]
    print(f"[diagnose] host={hw.get('hostname')} cpus={hw.get('logical_cpus')} "
          f"mem_mb={hw.get('memory_mib')} gpus={len(hw.get('gpus') or [])}")
    slurm = data["slurm"]
    print(f"[diagnose] slurm available={slurm.get('available')} "
          f"nodes_with_gpu={slurm.get('nodes_with_gpu')}")
    print(f"[diagnose] gravado: {out_json}")
    print(f"[diagnose] gravado: {md}")
    return 0


def cmd_validate_config(args: argparse.Namespace) -> int:
    """Valida os YAMLs de configuracao."""
    ok = True
    for name in ("hardware.yaml", "slurm.yaml", "spark.yaml", "benchmark.yaml", "report.yaml"):
        path = os.path.join(PROJECT_ROOT, "config", name)
        try:
            data = _load_yaml(name)
            print(f"[validate-config] {name}: OK ({len(data)} chaves)")
        except Exception as exc:  # noqa: BLE001
            ok = False
            print(f"[validate-config] {name}: ERRO {exc}")
    bench = _load_yaml("benchmark.yaml")
    dims = bench.get("dimensions", [])
    if not dims or not all(isinstance(d, int) and d > 0 for d in dims):
        print("[validate-config] benchmark.yaml: dimensions invalidas")
        ok = False
    return 0 if ok else 1


def _select_dimensions(cli_dims: str | None) -> list[int]:
    if cli_dims:
        return [int(x) for x in cli_dims.split(",") if x.strip()]
    return list(_load_yaml("benchmark.yaml").get("dimensions", [512]))


def cmd_run(args: argparse.Namespace) -> int:
    """Executa o benchmark no perfil escolhido."""
    import benchmark.runner as runner

    bench = _load_yaml("benchmark.yaml")
    dims = _select_dimensions(args.dimensions)
    dtype_list = bench.get("operation", {}).get("dtypes", ["float32"])
    selected_dtypes = [args.dtype] if args.dtype else list(dtype_list)
    seed = int(bench.get("operation", {}).get("seed", 42))
    exec_cfg = bench.get("execution", {})
    warmup = int(exec_cfg.get("warmup_runs", 1))
    reps = int(exec_cfg.get("repetitions", 5))
    validate = bool(exec_cfg.get("validate", True))
    tol = float(exec_cfg.get("validation_tolerance", 1e-3))
    max_val_dim = int(exec_cfg.get("max_validation_dim", 1024))

    profiles = []
    if args.profile == "all":
        for name, cfg in (bench.get("profiles") or {}).items():
            if cfg.get("enabled", True):
                profiles.append((name, int(cfg.get("gpus", 0))))
    else:
        gpus_by_profile = {"cpu": 0, "gpu1": 1, "gpu-1": 1, "gpu-n": args.gpus or 2}
        if args.profile not in gpus_by_profile:
            print(f"[run] perfil desconhecido: {args.profile}", file=sys.stderr)
            return 2
        profiles.append((args.profile if args.profile != "gpu1" else "gpu-1",
                         gpus_by_profile[args.profile]))

    for profile, n_gpus in profiles:
        for dtype in selected_dtypes:
            print(f"[run] perfil={profile} dimensoes={dims} dtype={dtype} "
                  f"gpus={n_gpus} warmup={warmup} reps={reps}")
            results = runner.run_profile(
                profile, dims, dtype, seed, warmup, reps, n_gpus,
                validate, tol, max_val_dim,
            )
            ok = sum(1 for r in results if r.get("status") == "ok")
            print(f"[run] concluido: {ok}/{len(results)} execucoes com status ok")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    """Consulta execucoes registradas."""
    raw = os.path.join(PROJECT_ROOT, "results", "raw")
    total = 0
    by_profile: dict[str, int] = {}
    if os.path.isdir(raw):
        for root, _, files in os.walk(raw):
            for name in files:
                if name.endswith(".json"):
                    total += 1
                    prof = os.path.basename(root)
                    by_profile[prof] = by_profile.get(prof, 0) + 1
    print(f"[status] total de arquivos de execucao: {total}")
    for prof, count in sorted(by_profile.items()):
        print(f"[status]   {prof}: {count}")
    return 0


def cmd_consolidate(args: argparse.Namespace) -> int:
    """Consolida resultados (idempotente)."""
    from analysis import consolidate

    meta = consolidate.consolidate(
        os.path.join(PROJECT_ROOT, "results", "raw"),
        os.path.join(PROJECT_ROOT, "results", "consolidated"),
    )
    print(f"[consolidate] validas={meta['valid_executions']} "
          f"invalidas={meta['invalid_executions']} clusters={meta['clusters']}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    """Gera relatorios, estatisticas e figuras."""
    import csv

    from analysis import plots
    from reports.consolidated_report import write_consolidated_report
    from reports.individual_report import write_individual_report

    cons = os.path.join(PROJECT_ROOT, "results", "consolidated")
    results_json = os.path.join(cons, "consolidated_results.json")
    stats_csv = os.path.join(cons, "consolidated_statistics.csv")
    perf_csv = os.path.join(cons, "consolidated_performance.csv")
    meta_json = os.path.join(cons, "consolidated_metadata.json")
    if not os.path.exists(results_json):
        print("[report] consolide primeiro: python3 src/main.py consolidate", file=sys.stderr)
        return 1

    with open(results_json, encoding="utf-8") as fh:
        executions = json.load(fh)
    with open(stats_csv, encoding="utf-8") as fh:
        stats_rows = list(csv.DictReader(fh))
    perf_rows = []
    if os.path.exists(perf_csv):
        with open(perf_csv, encoding="utf-8") as fh:
            perf_rows = list(csv.DictReader(fh))
    with open(meta_json, encoding="utf-8") as fh:
        metadata = json.load(fh)

    # Converte numericos para plots
    for r in stats_rows:
        for k in ("dimension", "count"):
            r[k] = int(float(r[k])) if r.get(k) not in (None, "") else 0
        for k in ("time_mean", "time_median", "time_stdev", "gflops_mean"):
            r[k] = float(r[k]) if r.get(k) not in (None, "") else None
    for r in perf_rows:
        r["dimension"] = int(float(r["dimension"])) if r.get("dimension") else 0
        for k in ("time_mean", "cpu_time_mean", "speedup_vs_cpu", "parallel_efficiency"):
            r[k] = float(r[k]) if r.get(k) not in (None, "") else None

    figures_dir = os.path.join(PROJECT_ROOT, "reports", "figures")
    figs = []
    for fn, arg in (
        (plots.plot_execution_time, stats_rows),
        (plots.plot_gflops, stats_rows),
        (plots.plot_speedup, perf_rows),
        (plots.plot_variability, stats_rows),
        (plots.plot_memory, executions),
    ):
        try:
            p = fn(arg, figures_dir)
            if p:
                figs.append(p)
        except Exception as exc:  # noqa: BLE001
            print(f"[report] aviso grafico {fn.__name__}: {exc}", file=sys.stderr)

    # Relatorios individuais por perfil
    by_profile: dict[str, list[dict]] = {}
    for r in executions:
        by_profile.setdefault(r.get("profile", "unknown"), []).append(r)
    indiv_dir = os.path.join(PROJECT_ROOT, "reports", "individual")
    for profile, rows in sorted(by_profile.items()):
        prof_stats = [s for s in stats_rows if s.get("profile") == profile]
        name = profile.replace("-", "_")
        write_individual_report(
            profile, prof_stats, rows,
            os.path.join(indiv_dir, f"report_{name}.md"),
        )
        print(f"[report] individual: report_{name}.md")

    # Infraestrutura
    infra_json = os.path.join(PROJECT_ROOT, "reports", "infrastructure", "infrastructure.json")
    infra = {}
    if os.path.exists(infra_json):
        with open(infra_json, encoding="utf-8") as fh:
            infra = json.load(fh)
    write_consolidated_report(
        infra, stats_rows, perf_rows, metadata, figs,
        os.path.join(PROJECT_ROOT, "reports", "consolidated", "consolidated_report.md"),
        executions=executions,
    )
    print("[report] consolidado: reports/consolidated/consolidated_report.md")
    return 0


def cmd_test(args: argparse.Namespace) -> int:
    """Executa a suite de testes."""
    import subprocess

    cmd = [sys.executable, "-m", "pytest", "-q", os.path.join(PROJECT_ROOT, "tests")]
    if not _has_module("pytest"):
        cmd = [sys.executable, "-m", "unittest", "discover", "-s", os.path.join(PROJECT_ROOT, "tests")]
    return subprocess.call(cmd, cwd=PROJECT_ROOT)


def _has_module(name: str) -> bool:
    try:
        __import__(name)
        return True
    except Exception:  # noqa: BLE001
        return False


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="main.py", description="HPC Spark Matrix Benchmark — CLI"
    )
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("diagnose", help="diagnostico da infraestrutura")
    sub.add_parser("validate-config", help="valida config/*.yaml")

    run = sub.add_parser("run", help="executa o benchmark")
    run.add_argument("--profile", required=True,
                     choices=["cpu", "gpu1", "gpu-1", "gpu-n", "all"])
    run.add_argument("--gpus", type=int, default=None, help="quantidade de GPUs (gpu-n)")
    run.add_argument("--dimensions", default=None, help="dimensoes separadas por virgula")
    run.add_argument("--dtype", default=None, choices=["float32", "float64"])

    sub.add_parser("status", help="consultar execucoes")
    sub.add_parser("consolidate", help="consolidar resultados")
    sub.add_parser("report", help="gerar relatorios e graficos")
    sub.add_parser("test", help="executar testes")
    return p


def main(argv: list[str] | None = None) -> int:
    if SRC_DIR not in sys.path:
        sys.path.insert(0, SRC_DIR)
    parser = build_parser()
    args = parser.parse_args(argv)
    handlers = {
        "diagnose": cmd_diagnose,
        "validate-config": cmd_validate_config,
        "run": cmd_run,
        "status": cmd_status,
        "consolidate": cmd_consolidate,
        "report": cmd_report,
        "test": cmd_test,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
