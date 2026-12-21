# Arquitetura — HPC Spark Matrix Benchmark

## 1. Decisão arquitetural (Fase 2)

A arquitetura separa **configuração do cluster** do **núcleo de processamento**:

```
config/*.yaml          -> fatos verificados (não presumidos)
src/discovery/         -> descoberta dinâmica
src/benchmark/         -> núcleo matemático (gerador, backends, validação)
src/spark/             -> orquestração Spark
src/slurm/             -> integração Slurm
src/metrics/           -> instrumentação
src/analysis/          -> estatística, consolidação, gráficos
src/reports/           -> relatórios
src/main.py            -> CLI
```

Trocar de cluster exige novo diagnóstico + atualização dos YAMLs; o núcleo
matemático e os relatórios não são reescritos.

## 2. Decisão de modalidade Spark (após diagnóstico de 2026-12-21)

### 2.1 Fatos

| Fato | Valor |
|---|---|
| Spark instalado no cluster | **não** (sem `SPARK_HOME`, `spark-submit`, módulo Lmod, `pyspark`) |
| Java do sistema | OpenJDK 1.8.0_392 (compatível com Spark 3.5.x) |
| Instalação em área do usuário | autorizada; venv `$HOME/hpc-benchmark-venv` com `pyspark==3.5.3` |
| Nós de cálculo | 36 CPUs, 376 GB, `ThreadsPerCore=1`, `OverSubscribe=EXCLUSIVE` |
| GPU no Slurm | **incerta / indisponível**: `Gres=(null)` em todos os 43 nós; `sbatch --gres=gpu:1` rejeitado com "Requested node configuration is not available" |

### 2.2 Modalidade escolhida

**Spark local dentro da alocação Slurm** (`master=local[CPUs alocados]`).

Motivo: há somente um nó por job neste cluster (as partições são `EXCLUSIVE` e o
trabalho distribuído entre nós exige MPI/Spark worker em cada nó, o que não está
disponível nem comprovado). O distribuidor de tarefas é o Slurm; o Spark orquestra
a execução no nó alocado.

`build_spark_config` deriva `master` e paralelismo de `SLURM_CPUS_PER_TASK` e
`SLURM_MEM_PER_NODE` — nunca de um valor fixo do cluster.

### 2.3 GPU

O backend GPU usa **CuPy (cuBLAS)** quando disponível. Como nenhum nó de cálculo
expõe GPU no Slurm até o momento, o runner grava `status = "gpu_unavailable"` em
vez de simular resultado GPU. Não há CuPy instalado ainda; a decisão sobre
instalação fica para quando a GPU nos nós for confirmada.

> **HIPÓTESE:** há GPUs V100 no nó de login. A regra 8 do memorial proíbe executar
> experimentos pesados no nó de login, então elas não são usadas como backend.

## 3. Fluxo de execução

```mermaid
flowchart TD
    A[diagnose] --> B[config/*.yaml]
    B --> C[sbatch benchmark_cpu.sbatch]
    C --> D[Slurm aloca nó]
    D --> E[run --profile cpu]
    E --> F[generate_pair N,N seed]
    F --> G[cpu_backend ou gpu_backend]
    G --> H[validation numpy independente]
    H --> I[results/raw/perfil/run-uuid.json]
    I --> J[consolidate idempotente]
    J --> K[report: estatísticas, figuras, relatórios]
```

## 4. Portabilidade

| Em outro cluster | Ação |
|---|---|
| Outra partição/nós | rodar `diagnose`, revisar `config/slurm.yaml` e o `#SBATCH` |
| Outro Python/Java/Spark | `diagnose` registra as versões; ajustar `requirements.txt` |
| GPU via GRES | adicionar `--gres=gpu:N` no sbatch após validar com `--test-only` |
| Múltiplos nós | trocar `spark.yaml` para `mode: standalone` e instruir workers |
