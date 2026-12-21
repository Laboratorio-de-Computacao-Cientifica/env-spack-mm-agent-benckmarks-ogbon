"""Gerenciamento da sessao Spark para o benchmark.

A multiplicacao continua sendo feita pelo backend escolhido (CPU/GPU);
Spark e usado para orquestrar a distribuicao dos blocos, quando habilitado.
"""
from __future__ import annotations

from typing import Any, Optional

from .spark_config import SparkConfig, build_spark_config, spark_env


class SparkManager:
    """Cria e encerra uma SparkSession, com fallback claro se ausente."""

    def __init__(self, config: Optional[SparkConfig] = None, enabled: bool = True):
        self.config = config or build_spark_config(use_spark=enabled)
        self.enabled = enabled
        self._spark = None
        self.available = False
        self.message = ""

    def start(self) -> bool:
        """Inicia a SparkSession. Retorna True se disponivel."""
        if not self.enabled:
            self.message = "spark desabilitado na configuracao"
            return False
        try:
            from pyspark.sql import SparkSession  # type: ignore
        except Exception as exc:  # noqa: BLE001
            self.message = f"pyspark ausente: {exc}"
            return False
        builder = (
            SparkSession.builder
            .appName("hpc-spark-matrix-benchmark")
            .master(self.config.master)
        )
        if self.config.driver_memory:
            builder = builder.config("spark.driver.memory", self.config.driver_memory)
        if self.config.executor_memory:
            builder = builder.config("spark.executor.memory", self.config.executor_memory)
        for k, v in self.config.extra_conf.items():
            builder = builder.config(k, v)
        try:
            self._spark = builder.getOrCreate()
            self.available = True
            self.message = "spark iniciado"
            return True
        except Exception as exc:  # noqa: BLE001
            self.message = f"falha ao iniciar spark: {exc}"
            self.available = False
            return False

    def stop(self) -> None:
        if self._spark is not None:
            try:
                self._spark.stop()
            except Exception:  # noqa: BLE001
                pass
            self._spark = None
        self.available = False

    @property
    def session(self) -> Any:
        return self._spark
