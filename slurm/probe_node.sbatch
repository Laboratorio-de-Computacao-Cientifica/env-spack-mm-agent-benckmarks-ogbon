#!/bin/bash
#SBATCH --job-name=gpu_probe
#SBATCH --output=reports/infrastructure/probe_%j.out
#SBATCH --error=reports/infrastructure/probe_%j.err
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:05:00

# Sonda somente leitura: identifica o nó, CPU e disponibilidade de GPU.
echo "NODE=$(hostname)"
echo "SLURM_JOB_ID=${SLURM_JOB_ID:-unset}"
echo "SLURM_JOB_PARTITION=${SLURM_JOB_PARTITION:-unset}"
echo "SLURM_JOB_ACCOUNT=${SLURM_JOB_ACCOUNT:-unset}"
echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"
echo "--- cpu ---"
lscpu 2>/dev/null | grep -E 'Model name|^CPU\(s\)|Thread|Core|Socket' | head -6
echo "--- mem ---"
free -g 2>/dev/null | head -3
echo "--- nvidia-smi -L ---"
nvidia-smi -L 2>&1 | head -5
echo "--- nvidia-smi query ---"
nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv,noheader 2>&1 | head -5
echo "--- /dev/nvidia* ---"
ls -1 /dev/nvidia* 2>&1 | head -10
echo "--- modules ---"
module list 2>&1 | head -10
echo "DONE"
