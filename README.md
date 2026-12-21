# HPC Spark Matrix Benchmark

Aplicação reprodutível de benchmark de multiplicação de matrizes densas em cluster
HPC, usando Apache Spark e Slurm, portável entre clusters. Construída conforme
`docs/memorial-benchmarks.md`.

## 1. Visão geral

O projeto descobre a infraestrutura (hardware, software, Slurm), adapta a
configuração do Spark aos recursos efetivamente alocados, executa a multiplicação
de matrizes densas em CPU e, quando disponível, em GPU, coleta métricas,
consolida os resultados e gera relatórios técnicos.

## 2. Objetivos

1. Identificar automaticamente os recursos computacionais disponíveis.
2. Configurar o ambiente Spark conforme a infraestrutura encontrada.
3. Submeter experimentos utilizando Slurm.
4. Executar multiplicação de matrizes densas em CPU.
5. Executar a mesma operação utilizando 1 GPU e múltiplas GPUs, quando disponíveis.
6. Coletar métricas de desempenho e utilização dos recursos.
7. Consolidar resultados e gerar relatórios individuais e comparativo.
8. Permitir a reprodução dos experimentos em outro cluster HPC.

## 3. Arquitetura

```
config/                 configuração externa (YAML) — fatos verificados, não presumidos
src/discovery/          descoberta de hardware, software e Slurm
src/benchmark/          gerador de matrizes, backends CPU/GPU, validação numérica
src/spark/              configuração e gerenciamento de Spark
src/slurm/              integração com Slurm
src/metrics/            instrumentação (CPU, GPU, execução)
src/analysis/           estatística, consolidação, gráficos
src/reports/            relatórios de infraestrutura, individuais e consolidado
src/main.py             CLI
slurm/                  scripts sbatch
scripts/                scripts auxiliares (setup, diagnose, consolidate, report)
tests/                  testes unitários
results/                dados brutos, consolidados e logs
reports/                relatórios e figuras
docs/                   documentação técnica
```

Detalhes em `docs/architecture.md` e `docs/methodology.md`.

```mermaid
flowchart TD
    subgraph Config["config/ (YAML)"]
        C1["hardware.yaml"]
        C2["slurm.yaml"]
        C3["spark.yaml"]
        C4["benchmark.yaml"]
        C5["report.yaml"]
    end

    subgraph Core["src/"]
        D["discovery/<br/>hardware · software · slurm"]
        B["benchmark/<br/>generator · cpu · gpu · validation · runner"]
        S["spark/<br/>config · manager"]
        L["slurm/<br/>manager"]
        M["metrics/<br/>execução · CPU · GPU"]
        A["analysis/<br/>statistics · consolidate · plots"]
        R["reports/<br/>infra · individual · consolidado"]
        CLI["main.py (CLI)"]
    end

    Config --> CLI
    CLI --> D
    CLI --> B
    B --> S
    B --> L
    B --> M
    M --> A
    A --> R
    D --> R
```

## 4. Infraestrutura necessária

- Cluster com Slurm (verificado: `ogbon`, Slurm 23.11.1).
- Python ≥ 3.9 (módulo `python/3.11.15` neste cluster).
- Java 8 ou 11 (OpenJDK 1.8.0_392 do sistema é compatível com Spark 3.5.x).
- GPU opcional; o perfil GPU é habilitado somente quando o backend está disponível.

## 5. Tecnologias

NumPy · PyYAML · Matplotlib · Apache Spark 3.5.3 (PySpark) · Slurm · CuPy (opcional, GPU)

## 6. Organização dos diretórios

Ver `docs/architecture.md`.

## 7. Pré-requisitos

```bash
module load python/3.11.15
```

## 8. Diagnóstico da infraestrutura

```bash
bash scripts/diagnose.sh
```

Gera `reports/infrastructure/infrastructure_report.md` e `.json`, com hardware,
software, partições, nós, GPUs e limitações.

## 9. Configuração do ambiente

```bash
bash scripts/setup_environment.sh
```

Cria `$HOME/hpc-benchmark-venv` com `numpy`, `PyYAML`, `matplotlib` e
`pyspark==3.5.3`. **Não** altera a configuração global do cluster.

## 10. Configuração do Spark

Spark roda em modo **local dentro da alocação Slurm** (`master=local[CPUs]`),
com paralelismo derivado de `SLURM_CPUS_PER_TASK`. Ver `docs/architecture.md`,
seção 2, para a justificativa e para as limitações verificadas.

## 11. Configuração do Slurm

Os `#SBATCH` não fixam partições no código. `config/slurm.yaml` guarda os fatos
verificados. Ajuste os scripts em `slurm/` conforme o cluster (exemplo de uso em
`docs/execution_guide.md`).

## 12. Configuração CPU/GPU

| Perfil | Comando |
|---|---|
| CPU | `python src/main.py run --profile cpu` |
| GPU-1 | `python src/main.py run --profile gpu-1` |
| GPU-N | `python src/main.py run --profile gpu-n --gpus 2` |
| Todos | `python src/main.py run --profile all` |

Sem backend GPU disponível, o runner grava `status = "gpu_unavailable"` — nunca
apresenta execução CPU como GPU.

## 13. Execução dos benchmarks

```bash
mkdir -p results/logs/slurm
sbatch --partition=<partição> --account=<conta> slurm/benchmark_cpu.sbatch
```

## 14. Parâmetros experimentais

`config/benchmark.yaml`: dimensões, dtypes, semente, aquecimento, repetições,
tolerância de validação.

## 15. Coleta de métricas

Ver `docs/metrics.md`.

## 16. Consolidação

```bash
bash scripts/consolidate.sh
```

Idempotente; gera CSV/JSON em `results/consolidated/`.

## 17. Geração dos relatórios

```bash
bash scripts/generate_reports.sh
```

Gera `reports/individual/`, `reports/consolidated/consolidated_report.md` e
figuras em `reports/figures/`.

## 18. Interpretação dos resultados

- A métrica principal é o tempo de **multiplicação**; o tempo total é separado.
- Resultados de dimensões, dtypes e clusters diferentes não são misturados.
- Resultados de nó compartilhado são indicativos.

## 19. Testes

```bash
python src/main.py test
# ou
python -m unittest discover -s tests -v
```

**30 testes unitários, executáveis sem GPU.** Todos passam (`Ran 30 tests ... OK`).

### 19.1 Cobertura por módulo

| Arquivo | Testes | O que verifica |
|---|---:|---|
| `tests/test_discovery.py` | 8 | CPU, memória, GPUs, dataclass de hardware, Python/software, parsing de partições e disponibilidade do Slurm |
| `tests/test_matrix_generator.py` | 5 | forma/dtype, reprodutibilidade com mesma semente, sementes diferentes geram matrizes diferentes, metadados do par, método inválido |
| `tests/test_matrix_multiplication.py` | 3 | correção da multiplicação, métricas do backend CPU (tempo, FLOPs, GFLOP/s), formato da disponibilidade GPU |
| `tests/test_validation.py` | 4 | validação completa e amostral aprovam resultado correto e **detectam** erro injetado |
| `tests/test_statistics.py` | 6 | FLOPs, GFLOP/s, speedup, eficiência paralela, resumo estatístico e caso vazio |
| `tests/test_consolidation.py` | 4 | só execuções válidas entram, aquecimento excluído, idempotência, deduplicação por `run_id`, cálculo de speedup |

### 19.2 Fluxo de verificação

```mermaid
flowchart LR
    A["config/*.yaml"] --> B["validate-config"]
    B --> C["diagnose"]
    C --> D["run --profile all"]
    D --> E["results/raw/*.json"]
    E --> F["consolidate"]
    F --> G["results/consolidated/*"]
    G --> H["report"]
    H --> I["reports/individual + consolidated + figures"]
    J["unittest 30 testes"] -.-> D
    J -.-> F
    J -.-> H
```

### 19.3 Evidências de execução dos testes

```text
$ python -m unittest discover -s tests -q
----------------------------------------------------------------------
Ran 30 tests in 14.493s

OK
```

```text
$ python src/main.py validate-config
[validate-config] hardware.yaml: OK (3 chaves)
[validate-config] slurm.yaml: OK (3 chaves)
[validate-config] spark.yaml: OK (1 chaves)
[validate-config] benchmark.yaml: OK (5 chaves)
[validate-config] report.yaml: OK (1 chaves)
```

## 20. Resultados experimentais

> **Condição de execução:** 150 execuções válidas (3 perfis × 2 dtypes × 5
> dimensões × 5 repetições, mais 30 de aquecimento excluídas), realizadas em
> `login5` (cluster `ogbon`), **fora do Slurm** (`job_id=None`), com 3 × Tesla
> V100-PCIE-32GB, 72 CPUs e 156 GB livres. A limitação está declarada
> automaticamente na seção 6 de `reports/consolidated/consolidated_report.md`.

### 20.1 Matriz experimental executada

```mermaid
flowchart TD
    subgraph Perfis["Perfis (3)"]
        P1["cpu<br/>0 GPU"]
        P2["gpu-1<br/>1 × V100"]
        P3["gpu-n<br/>3 × V100"]
    end
    subgraph Dtypes["Precisão (2)"]
        D1["float32"]
        D2["float64"]
    end
    subgraph Dims["Dimensões N (5)"]
        N1["512"]
        N2["1024"]
        N3["2048"]
        N4["4096"]
        N5["8192"]
    end
    Perfis --> Dtypes --> Dims --> R["1 aquecimento + 5 repetições<br/>= 180 registros<br/>150 válidos"]
```

### 20.2 Desempenho por dimensão (GFLOP/s médio)

| N | cpu f32 | gpu-1 f32 | gpu-n f32 | cpu f64 | gpu-1 f64 | gpu-n f64 |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 425 | 1 704 | 519 | 277 | 1 088 | 570 |
| 1024 | 766 | 6 195 | 3 645 | 351 | 3 564 | 3 313 |
| 2048 | 968 | 10 826 | 17 119 | 453 | 5 797 | 10 447 |
| 4096 | 1 098 | 11 840 | 31 254 | 576 | 6 112 | 16 288 |
| 8192 | 1 097 | 13 777 | 35 318 | 627 | 6 884 | 19 814 |

### 20.3 Tempo médio de multiplicação (s)

| N | cpu f32 | gpu-1 f32 | gpu-n f32 | cpu f64 | gpu-1 f64 | gpu-n f64 |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 0,000633 | 0,000158 | 0,000520 | 0,000974 | 0,000248 | 0,000472 |
| 1024 | 0,002812 | 0,000347 | 0,000597 | 0,006159 | 0,000603 | 0,000652 |
| 2048 | 0,017779 | 0,001587 | 0,001007 | 0,039677 | 0,002964 | 0,001647 |
| 4096 | 0,125219 | 0,011608 | 0,004398 | 0,238517 | 0,022487 | 0,008442 |
| 8192 | 1,004026 | 0,079813 | 0,031135 | 1,752890 | 0,159733 | 0,055491 |

### 20.4 Speedup e eficiência paralela

| N | dtype | perfil | speedup vs CPU | eficiência (÷ GPUs) |
|---:|---|---|---:|---:|
| 512 | float32 | gpu-1 | 4,00× | 4,00× |
| 512 | float32 | gpu-n | 1,22× | 0,41× |
| 1024 | float32 | gpu-1 | 8,10× | 8,10× |
| 1024 | float32 | gpu-n | 4,71× | 1,57× |
| 2048 | float32 | gpu-1 | 11,20× | 11,20× |
| 2048 | float32 | gpu-n | 17,66× | 5,89× |
| 4096 | float32 | gpu-1 | 10,79× | 10,79× |
| 4096 | float32 | gpu-n | 28,47× | 9,49× |
| 8192 | float32 | gpu-1 | 12,58× | 12,58× |
| 8192 | float32 | gpu-n | **32,25×** | **10,75×** |
| 8192 | float64 | gpu-1 | 10,97× | 10,97× |
| 8192 | float64 | gpu-n | **31,59×** | **10,53×** |

```mermaid
xychart-beta
    title "Speedup vs CPU (float32, N=8192)"
    x-axis ["cpu", "gpu-1", "gpu-n (3 V100)"]
    y-axis "Speedup (×)" 0 --> 35
    bar [1, 12.58, 32.25]
```

```mermaid
xychart-beta
    title "GFLOP/s por dimensão (float32)"
    x-axis ["512", "1024", "2048", "4096", "8192"]
    y-axis "GFLOP/s" 0 --> 36000
    line "cpu" [425, 766, 968, 1098, 1097]
    line "gpu-1" [1704, 6195, 10826, 11840, 13777]
    line "gpu-n" [519, 3645, 17119, 31254, 35318]
```

### 20.5 Leitura dos resultados

- **GPU-1 escala bem a partir de N=2048**: speedup de 11–13× sobre a CPU, com
  eficiência aparente acima de 1× porque a CPU usa 8 threads e a GPU usa cuBLAS
  em um único dispositivo — a comparação é entre arquiteturas, não entre núcleos
  equivalentes.
- **GPU-N só compensa em N ≥ 2048**: em N=512 e N=1024 o custo de dividir as
  linhas e sincronizar os dispositivos supera o ganho (eficiência 0,41× e 1,57×).
  Em N=8192 atinge 32,25× (float32) com eficiência de 10,75× sobre 3 GPUs.
- **float64 é ~2× mais lento que float32** em todos os perfis, como esperado
  (dobro de bytes por elemento e menor taxa de execução das unidades).
- **CPU satura em ~1 100 GFLOP/s (float32)** a partir de N=4096 — o BLAS do
  sistema (8 threads) já está no limite.

### 20.6 Validação numérica

Referência independente: NumPy em CPU. Aprovação por **erro relativo**
(`max_abs ≤ tolerância × escala`, tolerância 1e-3).

| Perfil | dtype | execuções | aprovadas | erro relativo máx. | erro absoluto máx. |
|---|---|---:|---:|---:|---:|
| cpu | float32 | 30 | 30 | 1,36e-06 | 2,81e-03 |
| cpu | float64 | 30 | 30 | 3,46e-15 | 7,28e-12 |
| gpu-1 | float32 | 30 | 30 | 2,24e-06 | 4,64e-03 |
| gpu-1 | float64 | 30 | 30 | 8,00e-15 | 1,68e-11 |
| gpu-n | float32 | 30 | 30 | 2,24e-06 | 4,64e-03 |
| gpu-n | float64 | 30 | 30 | 8,00e-15 | 1,68e-11 |

**180/180 execuções aprovadas.** O erro absoluto em float32 cresce com N
(~4,6e-3 em N=8192) porque a soma tem 8192 produtos; o erro relativo permanece
~2e-6, que é o critério correto para matriz densa.

### 20.7 Figuras geradas

| Arquivo | Conteúdo |
|---|---|
| `reports/figures/execution_time_comparison.png` | tempo médio por dimensão e perfil |
| `reports/figures/performance_gflops.png` | GFLOP/s por dimensão e perfil |
| `reports/figures/speedup_comparison.png` | speedup vs CPU |
| `reports/figures/execution_variability.png` | variabilidade entre repetições (desvio padrão) |
| `reports/figures/memory_consumption.png` | consumo de memória por execução |

### 20.8 Artefatos de saída

```text
results/
├── raw/{cpu,gpu-1,gpu-n}/run-<uuid>.json   180 registros brutos
└── consolidated/
    ├── consolidated_results.csv            150 execuções válidas
    ├── consolidated_results.json
    ├── consolidated_statistics.csv         estatísticas por (perfil, N, dtype)
    ├── consolidated_performance.csv        speedup e eficiência
    └── consolidated_metadata.json          contagem, inválidos, clusters
reports/
├── individual/report_{cpu,gpu_1,gpu_n}.md
├── consolidated/consolidated_report.md
└── figures/*.png
```

## 21. Reprodutibilidade

Sementes fixas, configuração em YAML, metadados completos por execução
(`matrix_meta`, `cluster`, `node`, `job_id`, versões de software).

## 22. Limitações

Ver `reports/infrastructure/infrastructure_report.md`, seção de limitações, e
`docs/troubleshooting.md`.

## 23. Solução de problemas

Ver `docs/troubleshooting.md`.

## 24. Referências

- `docs/memorial-benchmarks.md` — especificação do projeto.
- `docs/architecture.md`, `docs/methodology.md`, `docs/metrics.md`,
  `docs/execution_guide.md`, `docs/troubleshooting.md`.
