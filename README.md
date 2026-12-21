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
```

30 testes unitários, executáveis sem GPU.

## 20. Reprodutibilidade

Sementes fixas, configuração em YAML, metadados completos por execução
(`matrix_meta`, `cluster`, `node`, `job_id`, versões de software).

## 21. Limitações

Ver `reports/infrastructure/infrastructure_report.md`, seção de limitações, e
`docs/troubleshooting.md`.

## 22. Solução de problemas

Ver `docs/troubleshooting.md`.

## 23. Referências

- `docs/memorial-benchmarks.md` — especificação do projeto.
- `docs/architecture.md`, `docs/methodology.md`, `docs/metrics.md`,
  `docs/execution_guide.md`, `docs/troubleshooting.md`.
