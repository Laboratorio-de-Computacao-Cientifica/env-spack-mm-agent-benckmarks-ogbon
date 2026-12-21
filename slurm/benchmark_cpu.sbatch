#!/bin/bash
# Benchmark CPU em cpulongc (conta cpa-ia). Recursos nao sao presumidos:
# ajuste --cpus-per-task/--mem conforme o limite efetivo do cluster.
#SBATCH --job-name=hpc_bench_cpu
#SBATCH --partition=cpulongc
#SBATCH --account=cpa-ia
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --time=00:40:00
#SBATCH --output=results/logs/slurm/cpu-%j.out
#SBATCH --error=results/logs/slurm/cpu-%j.err

set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

# Ambiente do usuario (sem alterar config global)
source scripts/env-common.sh

echo "[cpu] node=$(hostname) job=${SLURM_JOB_ID} partition=${SLURM_JOB_PARTITION}"
echo "[cpu] cpus=${SLURM_CPUS_PER_TASK:-?} mem=${SLURM_MEM_PER_NODE:-?}"

"$PYTHON" src/main.py diagnose || true
"$PYTHON" src/main.py run --profile cpu --dimensions "${DIMS:-512,1024,2048}"
