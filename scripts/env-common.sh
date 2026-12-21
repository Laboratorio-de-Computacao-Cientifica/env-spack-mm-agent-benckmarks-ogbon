#!/usr/bin/env bash
# Ambiente comum aos jobs: modulo Python + venv do usuario (sem config global).
# Uso: source scripts/env-common.sh
set -uo pipefail

if command -v module >/dev/null 2>&1; then
  module load python/3.11.15 2>/dev/null || true
fi

VENV_DIR="${VENV_DIR:-$HOME/hpc-benchmark-venv}"
if [[ -f "$VENV_DIR/bin/activate" ]]; then
  # shellcheck disable=SC1091
  source "$VENV_DIR/bin/activate"
fi

export PYTHON="${PYTHON:-$(command -v python3 || command -v python || true)}"
export PYSPARK_PYTHON="${PYSPARK_PYTHON:-$PYTHON}"

# Java: usa JAVA_HOME se ausente (Spark 3.5 aceita Java 8/11/17)
if [[ -z "${JAVA_HOME:-}" ]] && command -v java >/dev/null 2>&1; then
  JAVA_BIN="$(readlink -f "$(command -v java)")"
  export JAVA_HOME="${JAVA_BIN%/bin/java}"
fi

# Spark instalado no venv: expor SPARK_HOME para logs/conf
if [[ -z "${SPARK_HOME:-}" && -d "$VENV_DIR/lib/python3.11/site-packages/pyspark" ]]; then
  export SPARK_HOME="$VENV_DIR/lib/python3.11/site-packages/pyspark"
fi
