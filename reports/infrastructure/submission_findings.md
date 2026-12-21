# Achados de submissão ao Slurm (verificados em 2026-12-21)

> Este arquivo não é regenerado por `python src/main.py diagnose`; o relatório
> `infrastructure_report.md` é regenerado e perde os anexos manuais.

## Resultados dos testes de submissão

| Teste | Resultado |
|---|---|
| `sbatch --partition=cpulongc --account=cpa-ia` | **aceito** (job submetido) |
| `sbatch --partition=gputestc --account=cpa-ia` | `Invalid account or account/partition combination specified` |
| `sbatch --partition=gpulongc --account=cpa-ia` | `Invalid account or account/partition combination specified` |
| `sbatch --partition=gputestc` (conta `none`) | `AssocMaxSubmitJobLimit` |
| `sbatch --partition=gpulongc` (conta `none`) | `AssocMaxSubmitJobLimit` |
| `sbatch --test-only --partition=cpulongc --account=cpa-ia --gres=gpu:1` | `Requested node configuration is not available` |
| `sbatch --partition=cpulongc --account=cpa-ia` (job real) | `Submitted batch job 799335` |

## Associações do usuário

```
Account  Partition   QOS      MaxJobs  MaxSubmit
none                  normal   0        0
cpa-ia   cpulongc    normal
```

- Conta `none` (default): `MaxJobs=0, MaxSubmit=0` — não permite submissão.
- Conta `cpa-ia`: associada **apenas** a `cpulongc`, QoS `normal`.
- `AccountingStorageEnforce = associations,limits,qos,safe` no slurm.conf.

## GPU nos nós

- `Gres=(null)` em todos os 43 nós do Slurm (embora `GresTypes = gpu`).
- `--gres=gpu:1` rejeitado com `Requested node configuration is not available`.
- Nenhuma GPU disponível nos nós de cálculo; as 3 V100 estão no nó de login
  (não uso para benchmarks — regra 8 do memorial).

## Fila em 2026-12-21

- `cpulongc`: 9 nós, todos `alloc` por um job de outro usuário (`julio.meneghini`,
  `TimeLimit=UNLIMITED`, `RunTime=1-08:19:37`, 8–9 nós). O job de benchmark
  aguarda com razão `(Resources)`.

## Software instalado pelo usuário (autorizado)

| Item | Valor |
|---|---|
| Venv | `$HOME/hpc-benchmark-venv` (Python 3.11.15) |
| Pacotes | numpy 2.4.6, PyYAML, matplotlib, pyspark 3.5.3 |
| Spark | 3.5.3, modo **local dentro da alocação Slurm** |
| Java | OpenJDK 1.8.0_392 do sistema (compatível com Spark 3.5.x) |
| CUDA | runtime 12.6 via driver 560.35.03; `nvcc` só via módulo `nvhpc-hpcx-cuda12/24.11` |
| Backend GPU | **indisponível** (sem CuPy; sem GPU nos nós do Slurm) |
| Spack | local em `$HOME/spack` (1.3.0.dev0), sem pacotes instalados |
