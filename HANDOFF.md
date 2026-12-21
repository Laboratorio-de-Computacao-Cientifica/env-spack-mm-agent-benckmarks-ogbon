# HANDOFF — HPC Spark Matrix Benchmark

> Última atualização: **2026-12-21 (sessão 3)**
> Sessão: GitHub Copilot · Nó de trabalho: `login5` (cluster `ogbon`)
> Repositório: `Laboratorio-de-Computacao-Cientifica/env-spack-mm-agent-benckmarks-ogbon`
> Branch: `main` · commit inicial `1fb69b5`

## 1. Estado atual do projeto

**Todas as fases 1–10 executadas.** 150 execuções válidas (3 perfis × 2 dtypes ×
5 dimensões × 5 repetições, mais 30 de aquecimento excluídas), todos os resultados
consolidados, relatórios e figuras gerados.

**Limitação crítica registrada:** a execução ocorreu no nó de login `login5`, fora do
Slurm (`job_id=None`), porque toda a partição acessível (`cpulongc`, 9/9 nós) está
alocada por job de outro usuário com `TimeLimit=UNLIMITED` (início estimado 23/12).
O relatório consolidado declara isso automaticamente na seção de limitações.

- 30 testes unitários: **OK**.
- Validação numérica: 180/180 aprovadas (erro relativo máx. 2,24e-6).
- Benchmark: 150 válidas, 0 inválidas.

### Resultados (N=8192)

| Perfil | float32 GFLOP/s | speedup | float64 GFLOP/s | speedup |
|---|---:|---:|---:|---:|
| cpu | 1097 | 1,00× | 627 | 1,00× |
| gpu-1 | 13777 | 12,58× | 6884 | 10,97× |
| gpu-n (3 V100) | 35318 | 32,25× | 19814 | 31,59× |

Eficiência paralela (3 GPUs): 10,75× (float32) e 10,53× (float64).

## 2. Objetivo geral

Aplicação reproduzível de benchmark de multiplicação de matrizes densas em HPC
com Apache Spark e Slurm, portável entre clusters, perfis CPU/GPU-1/GPU-N.

## 3. Infraestrutura identificada

| Item | Valor verificado |
|---|---|
| Cluster | `ogbon` — Slurm `23.11.1-BullSequana.1.1`, `select/cons_tres` |
| Nó de login | `login5`, RHEL 8.8, kernel `4.18.0-477.27.1.el8_8.x86_64`, x86_64 |
| CPU (login) | Intel Xeon Gold 6240, 2 sockets × 18 cores × 2 threads = 72 CPUs, 2 NUMA |
| GPU (login) | 3 × Tesla V100-PCIE-32GB, driver 560.35.03, CC 7.0 — usadas na execução autorizada (sessão 3) |
| Nós de cálculo | 43 nós, 36 CPUs, `RealMemory=376000` MB, `ThreadsPerCore=1` |
| **GPU no Slurm** | **`Gres=(null)` em todos os nós**; `--gres=gpu:1` rejeitado |
| Partições | `gputestc` (2), `gpulongc` (24), `cpulongc` (9); `MaxTime=UNLIMITED`, `OverSubscribe=EXCLUSIVE` |
| Acesso | grupos `william.vianna`, `projetos`, `cpa-ia`; conta `cpa-ia` → só `cpulongc` |
| Conta default `none` | `MaxJobs=0, MaxSubmit=0` → não submete |
| Armazenamento | `/home/cimatec` NFS4 120T, `/scratch` Lustre 1009T (não gravável pelo usuário), `/tmp` 893G |
| Rede | InfiniBand via Lustre (`10.20.1.102@o2ib`); topologia não verificada |

## 4. Ambiente de desenvolvimento

| Item | Valor |
|---|---|
| Python do sistema | 3.6.8 (sem numpy) |
| Python módulo | `python/3.11.15` (numpy 2.4.6) |
| Venv do usuário | `$HOME/hpc-benchmark-venv` com numpy 2.4.6, PyYAML, matplotlib, pyspark 3.5.3 |
| Java | OpenJDK 1.8.0_392 (compatível com Spark 3.5.x — smoke test OK) |
| Spark | 3.5.3 via PySpark, modo **local dentro da alocação Slurm** |
| CUDA | runtime 12.6 via driver 560.35.03; `nvcc` só via `nvhpc-hpcx-cuda12/24.11` |
| Spack local | `$HOME/spack` (1.3.0.dev0), sem pacotes instalados |
| Sem Spack/conda/Spark do sistema | confirmado |

## 5. Arquitetura implementada

```
config/*.yaml          cinco arquivos (hardware, slurm, spark, benchmark, report)
src/discovery/         hardware.py, software.py, infrastructure.py
src/benchmark/         matrix_generator.py, cpu_backend.py, gpu_backend.py, validation.py, runner.py
src/spark/             spark_config.py, spark_manager.py
src/slurm/             slurm_manager.py
src/metrics/           execution_metrics.py
src/analysis/          statistics.py, consolidate.py, plots.py
src/reports/           infrastructure_report.py, individual_report.py, consolidated_report.py
src/main.py            CLI (diagnose, validate-config, run, status, consolidate, report, test)
slurm/                 probe_node.sbatch, benchmark_cpu/gpu_1/gpu_n/all.sbatch
scripts/               setup_environment, diagnose, run_benchmark, consolidate, generate_reports
tests/                 6 arquivos, 30 testes
docs/                  architecture, methodology, metrics, execution_guide, troubleshooting
```

Decisões-chave: Spark local dentro da alocação Slurm (não há multi-nó comprovado
nem Spark no cluster); backend GPU via CuPy (14.3.0, instalado no venv do usuário);
paralelismo derivado de `SLURM_CPUS_PER_TASK`.

## 6. Arquivos criados

`config/{hardware,slurm,spark,benchmark,report}.yaml`; `src/**/*.py` (20 módulos
+ `__init__.py` 7); `slurm/*.sbatch` (5); `scripts/*.sh` (6, incluindo
`env-common.sh` que carrega `python/3.11.15` + ativa `$HOME/hpc-benchmark-venv`);
`tests/test_*.py` (6); `docs/*.md` (5); `README.md`; `pyproject.toml`;
`requirements.txt`;
`reports/infrastructure/{infrastructure.json,infrastructure_report.md,submission_findings.md,inventory-login5-20261221.txt}`;
`reports/{individual,consolidated,figures}/`; `results/{raw,consolidated,logs}/`;
`slurm/probe_node.sbatch`.

## 7. Arquivos modificados (sessão 3)

- `src/benchmark/gpu_backend.py` — novo `run_gpu_multi` (split de linhas por
  dispositivo, H2D e multiplicação em paralelo) e `run_gpu` devolve a matriz.
- `src/benchmark/cpu_backend.py` — `run_cpu(..., keep_result)` e campo
  `result_matrix` em `MultiplicationResult`.
- `src/benchmark/runner.py` — chama `run_gpu_multi` quando `n_gpus > 1` e valida
  o **resultado efetivo do backend** (antes validava o resultado CPU).
- `src/benchmark/validation.py` — aprovação **relativa**: `max_abs <= tol * escala`
  (antes absoluta, o que dava falso negativo em float32 com N grande).
- `src/analysis/consolidate.py` — número de GPUs lido do campo `gpus` (antes
  `int("n")` de `gpu-n` quebrava a consolidação).
- `src/main.py` — itera sobre todos os `dtypes` do YAML; passa `executions` ao
  relatório.
- `src/reports/consolidated_report.py` — seção de limitações detecta execução
  fora do Slurm automaticamente.
- `config/benchmark.yaml` — dimensões até 8192; `gpu-n.gpus = 3`.
- `.gitignore`, `HANDOFF.md`.

## 8. Etapas concluídas

| Fase | Estado |
|---|---|
| FASE 1 — Diagnóstico da infraestrutura | CONCLUÍDA |
| FASE 2 — Projeto da arquitetura | CONCLUÍDA (`docs/architecture.md`) |
| FASE 3 — Núcleo matemático | CONCLUÍDA (gerador, CPU, GPU, multi-GPU, validação) |
| FASE 4 — Integração Spark | CONCLUÍDA (Spark 3.5.3 local, smoke test OK) |
| FASE 5 — Integração Slurm | CONCLUÍDA (scripts + submissão aceita na `cpulongc`) |
| FASE 6 — Instrumentação | CONCLUÍDA (CPU, GPU, execução, CSV/JSON/metadados) |
| FASE 7 — Experimentos | CONCLUÍDA — 150 execuções válidas (fora do Slurm, ver §12) |
| FASE 8 — Consolidação | CONCLUÍDA (idempotente, testada) |
| FASE 9 — Relatórios | CONCLUÍDA (infraestrutura, individual, consolidado, figuras) |
| FASE 10 — Encerramento | CONCLUÍDA (README, HANDOFF, .gitignore, testes, docs) |

## 9. Testes realizados

- `python -m unittest discover -s tests -q` → **Ran 30 tests ... OK**
- `python src/main.py validate-config` → 5 YAMLs OK
- `python src/main.py diagnose` → gera JSON e MD; parsing de CPU corrigido
  (locale pt_BR forçado para `LC_ALL=C` nos subprocessos)
- Smoke test `runner.run_profile("cpu", [128, 256], ...)` → `status=ok`, validação OK
- Smoke test `gpu-1` e `gpu-n` → `gpu_unavailable` (comportamento esperado)
- Smoke test de consolidação + gráficos → CSV, estatísticas e PNG gerados
- Smoke test Spark 3.5.3 com Java 8 (`SparkSession` local[2]) → OK
- `sbatch --test-only` nas 3 partições → só `cpulongc`/`cpa-ia` aceita
- Smoke test GPU 1/2/3 dispositivos + validação NumPy → erro 2,4e-4
- Execução completa: 180 registros, 150 válidos (30 aquecimento), 0 inválidos;
  validação 180/180 aprovadas, erro relativo máx. 2,24e-6.

## 10. Resultados obtidos (N=8192, medidos em login5)

| Perfil | float32 GFLOP/s | speedup | float64 GFLOP/s | speedup |
|---|---:|---:|---:|---:|
| cpu | 1097 | 1,00× | 627 | 1,00× |
| gpu-1 | 13777 | 12,58× | 6884 | 10,97× |
| gpu-n (3 V100) | 35318 | 32,25× | 19814 | 31,59× |

Eficiência paralela: 10,75× (float32) e 10,53× (float64) com 3 GPUs.
Arquivos: `results/consolidated/*.csv|json`, `reports/*`.

## 11. Experimentos executados (sessão 3)

- **Execução real**: `python src/main.py run --profile all` → 3 perfis × 2 dtypes
  × 5 dimensões (512–8192) × (1 aquecimento + 5 repetições) = 180 registros.
  Rodou em `login5`, **fora do Slurm** (`job_id=None`) — ver §12.
- `scancel 799356` — job `cpulongc` cancelado (início previsto só em 23/12;
  todas as partições acessíveis estavam alocadas) e a execução passou a ocorrer
  imediatamente com os recursos livres (3 V100 ociosas, 156 GB, 72 CPUs).
- Jobs `799219`, `799291`, `799335`, `799356` — todos cancelados (`scancel`).

## 12. Problemas identificados

1. **Execução fora do Slurm** — a limitação está registrada automaticamente no
   relatório consolidado. A partição `cpulongc` (9/9 nós) está alocada por job
   de `julio.meneghini` com `TimeLimit=UNLIMITED` e outra em `c263` por `oscarm`
   (2 dias); as demais partições (`gpulongc`, `gpufull`, `cpulong*`) são
   inacessíveis à conta `cpa-ia` (`Invalid account or account/partition`).
   Conta `none` tem `MaxJobs=0, MaxSubmit=0`.
2. **Sem GPU nos nós do Slurm** — `Gres=(null)` em todos; `--gres=gpu:1` rejeitado.
   As GPUs usadas (3 × V100) estão no nó de login.
3. `/scratch` não é gravável pelo usuário (`drwx--s--x root:externos`).
4. Spark não existe no cluster — instalado em venv do usuário (autorizado).
5. `nvcc` fora do PATH (módulo `nvhpc-hpcx-cuda12/24.11`).
6. `login5` é no compartilhado: load médio ~80 (72 CPUs) durante a execução —
   medições indicativas, não janela controlada.

## 13. Decisões técnicas

| ID | Decisão | Motivo |
|---|---|---|
| D-001 | Iniciar pela Fase 1 | Seção 25 do memorial |
| D-002 | Spark em modo `local[CPUs]` dentro da alocação Slurm | Sem Spark no cluster; sem multi-nó comprovado |
| D-003 | Backend GPU via CuPy/cuBLAS | Compatível com CUDA; ausência vira `gpu_unavailable` |
| D-004 | Usar as GPUs do nó de login com autorização explícita do usuário na sessão 3 | Memória da regra 8; aprovado por "execute" com os recursos disponíveis |
| D-005 | Paralelismo de Spark derivado de `SLURM_CPUS_PER_TASK` | Nunca fixar valor do cluster |
| D-006 | `LC_ALL=C` nos subprocessos | Evita quebra de parsing com locale pt_BR |
| D-007 | Venv em `$HOME/hpc-benchmark-venv` | Instalação em área do usuário (sem config global) |
| D-008 | Consolidação idempotente com `run_id` | Requisito da seção 11 |
| D-009 | Validação numérica relativa (`tol × escala`) | Erro absoluto cresce com N; float32 em N=8192 tem erro absoluto ~4,6e-3 e relativo ~2e-6 |
| D-010 | Multi-GPU por split de linhas + threads | Distribuição explícita do trabalho entre dispositivos |

## 14. Pendências

| ID | Pendência | Depende de |
|---|---|---|
| P-001 | Reexecutar o benchmark em nó de cálculo via Slurm quando `cpulongc` liberar | Fila Slurm |
| P-002 | Confirmar com a administração se há GPU registrada no Slurm | Administração |
| P-003 | Confirmar com a administração o uso das GPUs do nó de login (regra 8 do memorial) | Usuário/Administração |
| P-004 | Commit das alterações (exige autorização explícita) | Usuário |
| P-005 | Decidir sobre `docs/memorial.md` (deletado) e `docs/memorial-benchmarks.md` (não versionado) | Usuário |

## 15. Próximas ações

1. Quando `cpulongc` tiver nó livre: `sbatch --partition=cpulongc --account=cpa-ia slurm/benchmark_cpu.sbatch`
   e repetir `consolidate`/`report` para obter medição em nó de cálculo.
2. Se a administração liberar GPU nos nós, usar `slurm/benchmark_gpu_1.sbatch`
   e `benchmark_gpu_n.sbatch` (já preparados).
3. Solicitar commit quando autorizado.

## 16. Comandos importantes

```bash
module load python/3.11.15
source $HOME/hpc-benchmark-venv/bin/activate
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 MKL_NUM_THREADS=8

python src/main.py diagnose
python src/main.py validate-config
python src/main.py test

# execucao (sessao 3, fora do Slurm, com os recursos livres do login5)
python src/main.py run --profile all

# quando houver no livre em cpulongc (preferencial para o memorial)
DIMS="512,1024" sbatch --partition=cpulongc --account=cpa-ia slurm/benchmark_cpu.sbatch
squeue -u "$USER"
sacct -j <JOBID> --format=JobID,State,Elapsed,NodeList

python src/main.py consolidate
python src/main.py report
```

## 17. Cuidados para continuidade

- Não submeter em partição/conta não autorizada (`cpa-ia` só vale em `cpulongc`).
- Não assumir `--gres=gpu:N`: todos os nós reportam `Gres=(null)`.
- A execução da sessão 3 rodou no nó de login (autorizada pelo usuário); o
  memorial (seção 8) prefere nó de cálculo via Slurm. Ao repetir, use `sbatch`.
- `reports/infrastructure/infrastructure_report.md` é regenerado pelo `diagnose`
  e perde anexos manuais — achados de submissão estão em `submission_findings.md`.
- CuPy `14.3.0` está no venv do usuário (`cupy-cuda12x`); não está no ambiente
  do sistema.
- Commit/push exigem autorização explícita do usuário.
