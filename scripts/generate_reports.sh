#!/usr/bin/env bash
# Gera relatorios individuais, consolidado e figuras.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
"$PY" src/main.py report
