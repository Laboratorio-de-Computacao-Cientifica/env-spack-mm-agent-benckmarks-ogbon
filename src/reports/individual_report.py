"""Relatorios individuais por perfil (secao 12 do memorial)."""
from __future__ import annotations

import os
from typing import Any


def render_individual_report(profile: str, stats_rows: list[dict],
                             execution_rows: list[dict]) -> str:
    lines: list[str] = []
    a = lines.append
    a(f"# Relatorio individual — perfil {profile}\n")
    a(f"Execucoes validas: {len(execution_rows)}\n")
    a("## Resumo estatistico\n")
    a("| Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |")
    a("|---:|---|---:|---:|---:|---:|---:|")
    for r in stats_rows:
        a(f"| {r['dimension']} | {r['dtype']} | {r['count']} | "
          f"{_fmt(r['time_mean'])} | {_fmt(r['time_median'])} | {_fmt(r['time_stdev'])} | "
          f"{_fmt(r['gflops_mean'])} |")
    a("")
    a("## Validacao numerica\n")
    validated = [r for r in execution_rows if (r.get("validation") or {}).get("validated")]
    a(f"- Execucoes com validacao aprovada: {len(validated)}/{len(execution_rows)}")
    errs = [(r.get("validation") or {}).get("max_absolute_error") for r in execution_rows]
    errs = [e for e in errs if e is not None]
    if errs:
        a(f"- Erro absoluto maximo observado: {max(errs):.3e}")
    a("")
    a("## Limitacoes\n")
    a("- Metricas de GPU so constam quando o backend GPU foi efetivamente usado.")
    a("- Tempo de multiplicacao e a metrica de comparacao; tempo total e separado.")
    return "\n".join(lines) + "\n"


def _fmt(v: Any) -> str:
    if v is None:
        return "-"
    try:
        return f"{float(v):.6g}"
    except (TypeError, ValueError):
        return str(v)


def write_individual_report(profile: str, stats_rows: list[dict],
                            execution_rows: list[dict], path: str) -> str:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(render_individual_report(profile, stats_rows, execution_rows))
    return path
