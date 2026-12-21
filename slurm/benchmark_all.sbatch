#!/bin/bash
# Executa todos os perfis habilitados em config/benchmark.yaml.
# Perfis sem backend GPU disponivel registram status=gpu_unavailable (nao
# sao apresentados como execucao GPU).
#SBATCH --job-name=hpc_bench_all
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --time=01:00:00
#SBATCH --output=results/logs/slurm/all-%j.out
#SBATCH --error=results/logs/slurm/all-%j.err

set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

source scripts/env-common.sh

"$PYTHON" src/main.py diagnose || true
"$PYTHON" src/main.py run --profile all --dimensions "${DIMS:-512,1024}"
