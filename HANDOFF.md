# HANDOFF — HPC Spark Matrix Benchmark

> Última atualização: **2026-12-21 (sessão 2)**
> Sessão: GitHub Copilot · Nó de trabalho: `login5` (cluster `ogbon`)
> Repositório: `Laboratorio-de-Computacao-Cientifica/env-spack-mm-agent-benckmarks-ogbon`
> Branch: `main` · commit inicial `1fb69b5`

## 1. Estado atual do projeto

**Fases 1–6 e 8–10 implementadas** (diagnóstico, arquitetura, núcleo matemático,
Spark, Slurm, instrumentação, consolidação, relatórios, documentação).
**Fase 7 (experimentos) pendente**: job `799356` submetido em `cpulongc` aguardando
recursos (`PENDING (Resources)`, início estimado `2026-12-23T16:07:17`).

- 30 testes unitários executados: **OK**.
- Smoke test do pipeline (`N=128/256`, CPU): **OK**, validação numérica aprovada.
- Perfis GPU: registram `status=gpu_unavailable` (nenhuma GPU no Slurm).
- Nenhum resultado de benchmark definitivo ainda (job aguardando fila).

## 2. Objetivo geral

Aplicação reproduzível de benchmark de multiplicação de matrizes densas em HPC
com Apache Spark e Slurm, portável entre clusters, perfis CPU/GPU-1/GPU-N.

## 3. Infraestrutura identificada

| Item | Valor verificado |
|---|---|
| Cluster | `ogbon` — Slurm `23.11.1-BullSequana.1.1`, `select/cons_tres` |
| Nó de login | `login5`, RHEL 8.8, kernel `4.18.0-477.27.1.el8_8.x86_64`, x86_64 |
| CPU (login) | Intel Xeon Gold 6240, 2 sockets × 18 cores × 2 threads = 72 CPUs, 2 NUMA |
| GPU (login) | 3 × Tesla V100-PCIE-32GB, driver 560.35.03, CC 7.0 (não usar — regra 8) |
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
nem Spark no cluster); backend GPU via CuPy (indisponível → `gpu_unavailable`);
paralelismo derivado de `SLURM_CPUS_PER_TASK`.

## 6. Arquivos criados

`config/{hardware,slurm,spark,benchmark,report}.yaml`; `src/**/*.py` (20 módulos
+ `__init__.py` 7); `slurm/*.sbatch` (5); `scripts/*.sh` (6, incluindo
`env-common.sh` que carrega `python/3.11.15` + ativa `$HOME/hpc-benchmark-venv`);
`tests/test_*.py` (6); `docs/*.md` (5); `README.md`; `pyproject.toml`;
`requirements.txt`;
`reports/infrastructure/{infrastructure.json,infrastructure_report.md,submission_findings.md,inventory-login5-20261221.txt}`;
`slurm/probe_node.sbatch`.

## 7. Arquivos modificados

`.gitignore` (entradas do memorial), `HANDOFF.md`, `reports/infrastructure/*`
(regenerados pelo diagnóstico).

## 8. Etapas concluídas

| Fase | Estado |
|---|---|
| FASE 1 — Diagnóstico da infraestrutura | CONCLUÍDA |
| FASE 2 — Projeto da arquitetura | CONCLUÍDA (`docs/architecture.md`) |
| FASE 3 — Núcleo matemático | CONCLUÍDA (gerador, CPU, GPU, validação, testes) |
| FASE 4 — Integração Spark | CONCLUÍDA (Spark 3.5.3 local, smoke test OK) |
| FASE 5 — Integração Slurm | CONCLUÍDA (scripts + submissão aceita na `cpulongc`) |
| FASE 6 — Instrumentação | CONCLUÍDA (CPU, GPU, execução, CSV/JSON/metadados) |
| FASE 7 — Experimentos | **PENDENTE** — job `799356` em fila |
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

## 10. Resultados obtidos

Nenhum resultado de benchmark definitivo (job em fila). O smoke test em `N=128`
deu ~40–50 GFLOP/s em CPU no nó de login (apenas validação de pipeline, não é
medição controlada).

## 11. Experimentos executados

- Job `799356` (`slurm/benchmark_cpu.sbatch`, `DIMS=512,1024`) — submetido em
  `cpulongc`/`cpa-ia`, **PENDING (Resources)**, início estimado 2026-12-23.
  Substituiu o `799335` (cancelado por ter sido submetido com o script antigo,
  sem `source scripts/env-common.sh`).
- Jobs `799219`, `799291` (sonda) e `799335` — cancelados (`scancel`).
- Nenhum benchmark pesado no nó de login.

## 12. Problemas identificados

1. **Sem GPU nos nós do Slurm** — `Gres=(null)` em todos; `--gres=gpu:1` rejeitado.
2. **`cpulongc` lotada** — 9/9 nós ocupados por job de `julio.meneghini`
   (`TimeLimit=UNLIMITED`, ~1 dia). Benchmark aguarda fila.
3. Conta `none` tem `MaxJobs=0, MaxSubmit=0`; só `cpa-ia`/`cpulongc` submete.
4. `/scratch` não é gravável pelo usuário (`drwx--s--x root:externos`).
5. Spark não existe no cluster — instalado em venv do usuário (autorizado).
6. `nvcc` fora do PATH (módulo `nvhpc-hpcx-cuda12/24.11`).
7. 43 nós do Slurm são `EXCLUSIVE`, mas `cpulongc` estava 100% alocada.
8. **Nota:** CuPy não foi instalado — sem GPU nos nós, não há teste possível.

## 13. Decisões técnicas

| ID | Decisão | Motivo |
|---|---|---|
| D-001 | Iniciar pela Fase 1 | Seção 25 do memorial |
| D-002 | Spark em modo `local[CPUs]` dentro da alocação Slurm | Sem Spark no cluster; sem multi-nó comprovado |
| D-003 | Backend GPU via CuPy/cuBLAS | Compatível com CUDA; ausência vira `gpu_unavailable` |
| D-004 | Não usar GPU do nó de login | Regra 8 do memorial |
| D-005 | Paralelismo de Spark derivado de `SLURM_CPUS_PER_TASK` | Nunca fixar valor do cluster |
| D-006 | `LC_ALL=C` nos subprocessos | Evita quebra de parsing com locale pt_BR |
| D-007 | Venv em `$HOME/hpc-benchmark-venv` | Instalação em área do usuário (sem config global) |
| D-008 | Consolidação idempotente com `run_id` | Requisito da seção 11 |

## 14. Pendências

| ID | Pendência | Depende de |
|---|---|---|
| P-001 | Aguardar job `799356` e rodar consolidação/relatórios | Fila Slurm |
| P-002 | Confirmar com a administração se há GPU registrada no Slurm | Administração |
| P-003 | Se houver GPU: instalar CuPy no venv e rodar perfis gpu-1/gpu-n | P-002 |
| P-004 | Revisar `config/benchmark.yaml` (dimensões 512..4096, 5 repetições) | P-001 |
| P-005 | Commit das alterações (exige autorização explícita) | Usuário |
| P-006 | Decidir sobre `docs/memorial.md` (deletado) e `docs/memorial-benchmarks.md` (não versionado) | Usuário |

## 15. Próximas ações

1. Verificar `squeue -u "$USER"`; quando `799356` terminar, rodar:
   `bash scripts/consolidate.sh` e `bash scripts/generate_reports.sh`.
2. Ler `results/logs/slurm/cpu-799356.out` para confirmar a execução.
3. Se autorizado, ampliar dimensões/repetições no `config/benchmark.yaml` e
   resubmeter.
4. Questionar a administração sobre GPU (`Gres`) para habilitar perfis GPU.

## 16. Comandos importantes

```bash
module load python/3.11.15
source $HOME/hpc-benchmark-venv/bin/activate

python src/main.py diagnose
python src/main.py validate-config
python src/main.py test

DIMS="512,1024" sbatch --partition=cpulongc --account=cpa-ia slurm/benchmark_cpu.sbatch
squeue -u "$USER"
sacct -j 799356 --format=JobID,State,Elapsed,NodeList

bash scripts/consolidate.sh
bash scripts/generate_reports.sh
```

## 17. Cuidados para continuidade

- Não submeter em partição/conta não autorizada (`cpa-ia` só vale em `cpulongc`).
- Não assumir `--gres=gpu:N`: todos os nós reportam `Gres=(null)`.
- Não rodar experimentos no nó de login.
- `reports/infrastructure/infrastructure_report.md` é regenerado pelo `diagnose`
  e perde anexos manuais — achados de submissão estão em `submission_findings.md`.
- Commit/push exigem autorização explícita do usuário.
