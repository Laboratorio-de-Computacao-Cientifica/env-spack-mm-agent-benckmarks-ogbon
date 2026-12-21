# Metodologia experimental

## 1. Operação matemática

C = A × B, com A e B matrizes densas N × N, geradas com semente fixa
(`numpy.random.default_rng(seed)`), dtype `float32` ou `float64`.

Cada experimento usa sementes distintas: A com `seed`, B com `seed + 1`, de modo
que a reprodução não depende da ordem de geração.

## 2. Geração dos dados

| Item | Registro |
|---|---|
| Dimensão N | `dimension` |
| Tipo numérico | `dtype` |
| Semente | `seed` |
| Método | `uniform` |
| Elementos | `N²` |
| Volume de memória | `elements × itemsize` |
| Identificador | `uniform-n{N}-{dtype}-s{seed}` |

## 3. Backends

| Perfil | Backend | Implementação |
|---|---|---|
| CPU | NumPy `matmul` (BLAS do sistema ou módulo) | `src/benchmark/cpu_backend.py` |
| GPU-1 | CuPy `matmul` (cuBLAS) no dispositivo | `src/benchmark/gpu_backend.py` |
| GPU-N | idem, por dispositivo | `src/benchmark/gpu_backend.py` |

Se o backend GPU não estiver disponível, o resultado é registrado com
`status = "gpu_unavailable"`. Nenhuma execução CPU é apresentada como GPU.

## 4. Aquisição do tempo

A métrica principal é o tempo de **multiplicação**: `time.perf_counter()`
envolvendo apenas a chamada de multiplicação (sincronizada em GPU). O tempo
total inclui geração, validação e descarga de resultado e é registrado a parte em
`time_total_seconds`.

## 5. Validação numérica

A referência independente é o NumPy em CPU:

- `N <= max_validation_dim` (1024): validação completa (`validate_full`).
- `N > max_validation_dim`: amostragem de linhas e colunas (`validate_sampled`),
  sem manter duas cópias completas da matriz.

Registra erro absoluto máximo, erro absoluto total, erro relativo máximo,
tolerância e status.

## 6. Repetições e aquecimento

- `warmup_runs` (padrão 1) executadas e **excluídas** das estatísticas.
- `repetitions` (padrão 5) válidas por configuração.

## 7. Estatísticas

Média, mediana, desvio padrão, mínimo, máximo e coeficiente de variação
(`src/analysis/statistics.py`). GFLOPS = FLOPs / (tempo × 10⁹), com
FLOPs = 2·N³ for square matrices. Speedup = Tempo_CPU / Tempo_GPU.
Eficiência paralela = Speedup / nº de GPUs.

## 8. Controle experimental

Sempre que possível os experimentos compartilham entradas, sementes e parâmetros.
A carga do nó no instante do experimento é registrada em `loadavg`. O cluster
usa `OverSubscribe=EXCLUSIVE`, mas o nó pode estar sob carga anterior; o
`timestamp` e `cpu_metrics` permitem identificar essa condição.

## 9. Limitações

- Comparações entre perfis só fazem sentido na mesma dimensão, dtype, cluster e
  configuração de hardware.
- Resultados de um nó compartilhado são indicativos, não janela controlada.
- Quando não houver backend GPU disponível, os resultados GPU não existem.
