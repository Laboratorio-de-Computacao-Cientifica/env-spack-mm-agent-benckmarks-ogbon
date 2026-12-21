"""Relatorio consolidado (secao 13 do memorial)."""
from __future__ import annotations

import os
from typing import Any


def render_consolidated_report(
    infrastructure: dict[str, Any],
    stats_rows: list[dict],
    perf_rows: list[dict],
    metadata: dict[str, Any],
    figures: list[str],
    executions: list[dict] | None = None,
) -> str:
    lines: list[str] = []
    a = lines.append
    hw = infrastructure.get("hardware", {})
    sw = infrastructure.get("software", {})
    slurm = infrastructure.get("slurm", {})

    a("# Relatorio Consolidado — HPC Spark Matrix Benchmark\n")
    a(f"- Gerado em: {metadata.get('generated_at')}")
    a(f"- Execucoes validas: {metadata.get('valid_executions')}")
    a(f"- Execucoes invalidas: {metadata.get('invalid_executions')}")
    a(f"- Clusters: {metadata.get('clusters')}\n")

    a("## 1. Infraestrutura\n")
    a(f"- Host: `{hw.get('hostname')}` | {hw.get('os_release')}")
    a(f"- CPU: {hw.get('cpu_model')} ({hw.get('logical_cpus')} CPUs logicas)")
    a(f"- Memoria: {hw.get('memory_mib')} MB")
    a(f"- GPUs visiveis: {len(hw.get('gpus') or [])}")
    a(f"- Python {sw.get('python_version')}, numpy {sw.get('numpy_version')}, "
      f"Spark {sw.get('spark_version')}, pyspark {sw.get('pyspark_version')}")
    a(f"- Slurm: {slurm.get('version')} | particoes: "
      f"{[p.get('name') for p in (slurm.get('partitions') or [])]}\n")

    a("## 2. Metodologia\n")
    a("- Operacao: C = A x B, matrizes quadradas N x N, float32/float64, semente fixa.")
    a("- Backend CPU: NumPy (BLAS subjacente). Backend GPU: CuPy (cuBLAS) quando disponivel.")
    a("- Tempo de multiplicacao e a metrica principal; tempo total e reportado a parte.")
    a("- Aquecimento separado e excluido das estatisticas.\n")

    a("## 3. Resultados individuais (estatisticas)\n")
    a("| Perfil | Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |")
    a("|---|---:|---|---:|---:|---:|---:|---:|")
    for r in stats_rows:
        a(f"| {r['profile']} | {r['dimension']} | {r['dtype']} | {r['count']} | "
          f"{_f(r['time_mean'])} | {_f(r['time_median'])} | {_f(r['time_stdev'])} | "
          f"{_f(r['gflops_mean'])} |")
    a("")

    a("## 4. Comparacao de desempenho\n")
    if perf_rows:
        a("| Dimensao | Dtype | Perfil | Tempo medio (s) | Tempo CPU (s) | Speedup | Eficiencia |")
        a("|---:|---|---|---:|---:|---:|---:|")
        for r in perf_rows:
            a(f"| {r['dimension']} | {r['dtype']} | {r['profile']} | {_f(r['time_mean'])} | "
              f"{_f(r['cpu_time_mean'])} | {_f(r['speedup_vs_cpu'])} | "
              f"{_f(r['parallel_efficiency'])} |")
    else:
        a("_Sem comparacao entre perfis: nao ha execucoes validas de mais de um perfil._")
    a("")

    a("## 5. Figuras\n")
    if figures:
        for fig in figures:
            a(f"- `{fig}`")
    else:
        a("_Nenhum grafico gerado (dados insuficientes)._")
    a("")

    a("## 6. Limitacoes\n")
    # Detecta se as execucoes ocorreram sob o Slurm (job_id presente)
    execs = executions or []
    sem_job = [e for e in execs if not e.get("job_id")]
    nos = sorted({e.get("node") for e in execs if e.get("node")})
    if execs and len(sem_job) == len(execs):
        a(f"- **Execucao fora do Slurm**: nenhuma das {len(execs)} execucoes "
          f"possui `job_id`; rodaram no no `{', '.join(nos)}`. O memorial (secao 8) "
          f"exige Slurm para execucoes computacionalmente relevantes; estas "
          f"medicoes sao indicativas e nao substituem um job em no de calculo.")
    elif sem_job:
        a(f"- {len(sem_job)} de {len(execs)} execucoes sem `job_id` (fora do Slurm).")
    if nos:
        a(f"- Nos das execucoes: {', '.join(nos)}.")
    a("- Resultados de um no compartilhado sao indicativos, nao janela controlada.")
    a("- Comparacoes entre clusters exigem identificacao de hardware/software.")
    a("- Onde nao houve backend GPU efetivo, nao ha resultados GPU.")
    a("")
    return "\n".join(lines) + "\n"


def _f(v: Any) -> str:
    if v is None:
        return "-"
    try:
        return f"{float(v):.6g}"
    except (TypeError, ValueError):
        return str(v)


def write_consolidated_report(infrastructure, stats_rows, perf_rows, metadata,
                              figures, path, executions=None) -> str:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(render_consolidated_report(infrastructure, stats_rows, perf_rows,
                                            metadata, figures, executions))
    return path
