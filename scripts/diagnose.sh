#!/usr/bin/env bash
# Diagnostico de infraestrutura (somente leitura) via CLI do projeto.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
"$PY" src/main.py diagnose
