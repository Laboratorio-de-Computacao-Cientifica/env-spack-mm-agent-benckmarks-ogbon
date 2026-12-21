"""Configuracao de Spark adaptada aos recursos alocados pelo Slurm (secao 5.1)."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class SparkConfig:
    master: str = "local[*]"
    deploy_mode: str = "client"
    driver_memory: Optional[str] = None
    executor_memory: Optional[str] = None
    executor_cores: Optional[int] = None
    driver_cores: Optional[int] = None
    parallelism: Optional[int] = None
    extra_conf: dict[str, str] = field(default_factory=dict)


def allocated_resources() -> dict[str, Optional[int]]:
    """Le os recursos efetivamente concedidos pelo Slurm ao job atual."""
    cpus_raw = os.environ.get("SLURM_CPUS_PER_TASK") or os.environ.get("SLURM_CPUS_ON_NODE")
    mem_raw = os.environ.get("SLURM_MEM_PER_NODE")
    cpus = int(cpus_raw) if (cpus_raw or "").isdigit() else None
    mem_mb = int(mem_raw) if (mem_raw or "").isdigit() else None
    return {"cpus": cpus, "memory_mb": mem_mb}


def build_spark_config(use_spark: bool = True, task_multiplier: int = 4) -> SparkConfig:
    """Constroi a configuracao de Spark respeitando os limites do job.

    O paralelismo e derivado dos CPUs efetivamente alocados, nunca de um
    numero fixo do cluster.
    """
    res = allocated_resources()
    cpus = res["cpus"] or (os.cpu_count() or 1)
    mem_mb = res["memory_mb"]

    cfg = SparkConfig()
    if not use_spark:
        cfg.master = "local[1]"
        return cfg

    cfg.master = f"local[{cpus}]"
    cfg.parallelism = cpus * task_multiplier
    if mem_mb:
        per_worker = max(1, int(mem_mb * 0.75) // max(1, cpus))
        cfg.driver_memory = f"{int(mem_mb * 0.25)}m"
        cfg.executor_memory = f"{per_worker}m"
    cfg.extra_conf = {
        "spark.driver.memoryOverhead": "512m",
        "spark.executor.memoryOverhead": "512m",
        "spark.sql.shuffle.partitions": str(cfg.parallelism),
    }
    return cfg


def spark_env() -> dict[str, str]:
    """Variaveis de ambiente para execucao de Spark."""
    env = dict(os.environ)
    env.setdefault("PYSPARK_PYTHON", os.environ.get("PYSPARK_PYTHON", "python3"))
    env.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
    return env
