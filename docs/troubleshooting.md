# Solução de problemas

## `sbatch: error: AssocMaxSubmitJobLimit`

Limite de submissão atingido ou conta/partição sem associação. Verifique com
`sacctmgr -n show assoc user="$USER" format=Account,Partition` e tente com
`--account` autorizado naquela partição.

## `Invalid account or account/partition combination specified`

A conta do usuário não pertence à partição. É o caso de `cpa-ia` em `gputestc`
e `gpulongc` (verificado em 2026-12-21).

## `Requested node configuration is not available` ao usar `--gres=gpu:1`

Nenhum nó do Slurm tem GPU registrada (`Gres=(null)` em todos). Confirme com
`scontrol show nodes | grep 'Gres=' | sort -u` e com a administração.

## `PENDING (Resources)`

Não há nó livre. Em `cpulongc` os 9 nós estavam alocados por outro usuário em
2026-12-21. Use `squeue -p <partição> -o "%i %u %T %M %L %N"`.

## `spark` não encontrado / `pyspark ausente`

Não há Spark no cluster. Use o venv do usuário (`scripts/setup_environment.sh`).
O Java do sistema (OpenJDK 1.8) é compatível com Spark 3.5.x.

## `nvcc` não encontrado

O CUDA vem via módulo: `module load nvhpc-hpcx-cuda12/24.11`. O `nvcc` fica em
`/opt/share/nvidia/hpc_sdk/Linux_x86_64/24.11/compilers/bin/nvcc`.

## NumPy não encontrado no Python do sistema

O Python do sistema (3.6.8) não tem numpy. Use `module load python/3.11.15` e o
venv do projeto.

## Validação numérica falha

Verifique a tolerância em `config/benchmark.yaml`
(`execution.validation_tolerance`). Para `float32`, erros absolutos da ordem de
1e-5 ou menos são esperados; ajuste a tolerância conforme a dimensão.

## Perfil GPU registra `gpu_unavailable`

Comportamento esperado quando não há GPU visível no nó. Não é falha do código:
o registro é feito explicitamente para não apresentar execução CPU como GPU.
