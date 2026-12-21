#!/usr/bin/env bash
# Executa o benchmark no ambiente atual (usar DENTRO de um job Slurm).
# Uso: run_benchmark.sh <perfil> [dimensoes]
#   perfil: cpu | gpu-1 | gpu-n   (gpu-n usa --gpus)
set -euo pipefail
cd "$(dirname "$0")/.."

PROFILE="${1:-cpu}"
DIMS="${2:-512,1024}"
PY="${PYTHON:-python3}"

if [[ "$PROFILE" == "gpu-n" ]]; then
  GPUS="${GPUS:-1}"
  exec "$PY" src/main.py run --profile gpu-n --gpus "$GPUS" --dimensions "$DIMS"
fi
exec "$PY" src/main.py run --profile "$PROFILE" --dimensions "$DIMS"
