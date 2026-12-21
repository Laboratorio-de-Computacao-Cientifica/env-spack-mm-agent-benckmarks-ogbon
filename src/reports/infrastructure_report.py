"""Relatorio de infraestrutura a partir do JSON de diagnostico (secao 3.3)."""
from __future__ import annotations

import os
from typing import Any


def render_infrastructure_report(data: dict[str, Any]) -> str:
    hw = data.get("hardware", {})
    sw = data.get("software", {})
    slurm = data.get("slurm", {})
    lines: list[str] = []
    a = lines.append

    a("# Relatorio de Infraestrutura\n")
    a(f"- Gerado em: {data.get('generated_at')}\n")

    a("## Hardware\n")
    a(f"- Host: `{hw.get('hostname')}`")
    a(f"- SO: {hw.get('os_release')} (kernel {hw.get('kernel')}, {hw.get('arch')})")
    a(f"- CPU: {hw.get('cpu_model')} — {hw.get('sockets')} sockets x "
      f"{hw.get('cores_per_socket')} cores x {hw.get('threads_per_core')} threads "
      f"= {hw.get('logical_cpus')} CPUs logicas, {hw.get('numa_nodes')} NUMA")
    a(f"- Memoria: {hw.get('memory_mib')} MB\n")
    gpus = hw.get("gpus") or []
    if gpus:
        a("### GPUs\n")
        for g in gpus:
            a(f"- gpu{g.get('index')}: {g.get('model')} ({g.get('memory_mib')} MiB, "
              f"driver {g.get('driver')}, cc {g.get('compute_capability')}, uuid {g.get('uuid')})")
        a("")
    else:
        a("### GPUs\n- nenhuma GPU visivel neste no\n")

    a("### Armazenamento\n")
    for s in (hw.get("storage") or []):
        a(f"- {s.get('mount')}: {s.get('size')} total, {s.get('avail')} livre "
          f"({s.get('use_percent')}) [{s.get('filesystem')}]")
    a("")

    a("## Software\n")
    a(f"- Python: {sw.get('python_version')} ({sw.get('python_path')}), numpy {sw.get('numpy_version')}")
    a(f"- Java: {sw.get('java_version')} (JAVA_HOME={sw.get('java_home')})")
    a(f"- Spark: {sw.get('spark_version')} (SPARK_HOME={sw.get('spark_home')}, "
      f"spark-submit={sw.get('spark_submit')}, pyspark={sw.get('pyspark_version')})")
    a(f"- CUDA: {sw.get('cuda_version')} (nvcc={sw.get('nvcc_version')}, driver={sw.get('nvidia_driver')})")
    a(f"- gcc: {sw.get('gcc_version')} | OpenMPI: {sw.get('openmpi_version')}")
    a(f"- Modulos: {sw.get('modules_system')} | carregados: {sw.get('module_list')}")
    a(f"- Spack: {sw.get('spack')}\n")

    a("## Slurm\n")
    if slurm.get("available"):
        a(f"- Versao: {slurm.get('version')} | cluster: {slurm.get('cluster')}")
        a(f"- SelectType: {slurm.get('select_type')} | GresTypes: {slurm.get('gres_types')}")
        a(f"- Nos com GPU (GRES): {slurm.get('nodes_with_gpu') or 'nenhum'}")
        a("- Particoes:")
        for p in (slurm.get("partitions") or []):
            a(f"  - `{p.get('name')}`: {p.get('nodes')} nos x {p.get('cpus_per_node')} CPUs x "
              f"{p.get('memory_per_node_mb')} MB, timelimit={p.get('timelimit')}, gres={p.get('gres')}")
        a(f"- Job atual: {slurm.get('job_id')} (particao {slurm.get('job_partition')}, no {slurm.get('job_node')})\n")
    else:
        a("- Slurm indisponivel neste no\n")
    return "\n".join(lines) + "\n"


def write_infrastructure_report(data: dict[str, Any], path: str) -> str:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    text = render_infrastructure_report(data)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path
