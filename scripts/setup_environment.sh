#!/usr/bin/env bash
# Cria venv do usuario e instala dependencias (numpy, PyYAML, matplotlib, pyspark).
# NAO altera configuracao global do cluster.
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHON_BIN="${PYTHON:-python3}"
VENV_DIR="${VENV_DIR:-$HOME/hpc-benchmark-venv}"

if [[ ! -d "$VENV_DIR" ]]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR"
fi
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo "Ambiente pronto em $VENV_DIR"
