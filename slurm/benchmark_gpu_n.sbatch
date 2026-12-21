#!/bin/bash
# Benchmark GPU-N (multiplas GPUs). Requer confirmar a politica de GPU no cluster.
#SBATCH --job-name=hpc_bench_gpun
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --time=00:30:00
#SBATCH --output=results/logs/slurm/gpun-%j.out
#SBATCH --error=results/logs/slurm/gpun-%j.err

set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

source scripts/env-common.sh
GPUS="${GPUS:-2}"
echo "[gpun] node=$(hostname) job=${SLURM_JOB_ID} gpus=$GPUS CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"

nvidia-smi -L 2>&1 || true
"$PYTHON" src/main.py diagnose || true
"$PYTHON" src/main.py run --profile gpu-n --gpus "$GPUS" --dimensions "${DIMS:-512,1024}"
