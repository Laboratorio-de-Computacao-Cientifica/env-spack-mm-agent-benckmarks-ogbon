# Métricas

## 1. Registro por execução

Cada execução é gravada em `results/raw/<perfil>/run-<uuid>.json` contendo:

| Campo | Descrição |
|---|---|
| `experiment_id` | `<perfil>-N<dim>-<dtype>` |
| `run_id` | UUID da execução |
| `cluster`, `node`, `job_id` | identificação da infraestrutura |
| `timestamp` | data/hora UTC |
| `profile`, `dimension`, `dtype`, `seed` | parâmetros do experimento |
| `cpus`, `gpus`, `gpu_devices` | recursos efetivos |
| `memory_mb` | RSS do processo |
| `time_multiplication_seconds` | métrica principal |
| `time_total_seconds` | tempo total |
| `time_spark_seconds` | tempo Spark, quando aplicável |
| `time_transfer_seconds` | H2D/D2H, quando aplicável |
| `flops`, `gflops` | operações e desempenho |
| `status` | `ok` ou `gpu_unavailable` |
| `validation` | erro absoluto/relativo, método, status |
| `cpu_metrics` | loadavg no instante |
| `gpu_metrics` | utilização, memória, temperatura, potência |
| `warmup`, `repetition` | flag de aquecimento e índice |
| `backend`, `device` | backend usado e dispositivo |
| `matrix_meta` | metadados das matrizes geradas |

## 2. CPU

- Modelo (via `lscpu`), CPUs lógicas, alocação do Slurm
- Carga média (`loadavg`)
- Memória do processo (`VmRSS`)

## 3. GPU

Via `nvidia-smi --query-gpu`: índice, nome, utilização GPU/memória, memória usada,
temperatura, potência. Individual por dispositivo.

## 4. Desempenho derivado

| Métrica | Fórmula |
|---|---|
| FLOPs | 2 × N³ |
| GFLOP/s | FLOPs / (tempo_s × 10⁹) |
| Speedup | Tempo_CPU / Tempo_GPU |
| Eficiência paralela | Speedup / nº de GPUs |
| CV | desvio padrão / média |

## 5. Arquivos consolidados

| Arquivo | Conteúdo |
|---|---|
| `results/consolidated/consolidated_results.csv` | execuções válidas |
| `results/consolidated/consolidated_results.json` | idem (JSON) |
| `results/consolidated/consolidated_statistics.csv` | estatísticas por (perfil, dimensão, dtype) |
| `results/consolidated/consolidated_performance.csv` | speedup e eficiência |
| `results/consolidated/consolidated_metadata.json` | contagem, inválidos, clusters |

A consolidação é **idempotente**: reexecutá-la sobrescreve os arquivos
consolidados e não altera `results/raw/`.
