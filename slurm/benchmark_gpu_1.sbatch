#!/bin/bash
# Benchmark GPU-1. ATENCAO: o diagnostico de 2026-12-21 mostrou Gres=(null) em
# todos os nos do Slurm deste cluster; --gres=gpu:1 pode nao ser aceito.
# Procure NODE_GPU_PARTITION/NODE_GPU_ONLY ou ajuste apos confirmar com a administracao.
#SBATCH --job-name=hpc_bench_gpu1
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --time=00:30:00
#SBATCH --output=results/logs/slurm/gpu1-%j.out
#SBATCH --error=results/logs/slurm/gpu1-%j.err

set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

source scripts/env-common.sh
echo "[gpu1] node=$(hostname) job=${SLURM_JOB_ID} CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"

nvidia-smi -L 2>&1 || true
"$PYTHON" src/main.py diagnose || true
"$PYTHON" src/main.py run --profile gpu-1 --dimensions "${DIMS:-512,1024}"
