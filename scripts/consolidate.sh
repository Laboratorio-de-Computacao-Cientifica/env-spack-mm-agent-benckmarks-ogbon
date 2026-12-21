#!/usr/bin/env bash
# Consolida resultados brutos em CSV/JSON/estatisticas (idempotente).
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
"$PY" src/main.py consolidate
