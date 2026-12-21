# Guia de execução

## 1. Preparar o ambiente (uma vez)

```bash
module load python/3.11.15
bash scripts/setup_environment.sh      # cria $HOME/hpc-benchmark-venv
```

Instala `numpy`, `PyYAML`, `matplotlib`, `pyspark==3.5.3` no venv do usuário —
**sem** alterar a configuração global do cluster.

## 2. Diagnóstico

```bash
source $HOME/hpc-benchmark-venv/bin/activate
bash scripts/diagnose.sh
```

Gera `reports/infrastructure/infrastructure_report.md` e `.json`.

## 3. Validar configurações

```bash
python src/main.py validate-config
```

## 4. Submeter benchmark (Slurm)

```bash
mkdir -p results/logs/slurm
sbatch --partition=<partição> --account=<conta> slurm/benchmark_cpu.sbatch
```

Ajuste os `#SBATCH` conforme o cluster real. Não há partição fixa no código:
`config/slurm.yaml` guarda os factos verificados.

Acompanhamento:

```bash
squeue -u "$USER"
sacct -j <JOB_ID> --format=JobID,State,Elapsed,NodeList
```

## 5. Consultar / consolidar / relatar

```bash
python src/main.py status
bash scripts/consolidate.sh
bash scripts/generate_reports.sh
```

## 6. Testes

```bash
python src/main.py test
# ou
python -m unittest discover -s tests -q
```

Os testes unitários rodam sem GPU.

## 7. Perfis

| Perfil | Comando |
|---|---|
| CPU | `python src/main.py run --profile cpu` |
| GPU-1 | `python src/main.py run --profile gpu-1` |
| GPU-N | `python src/main.py run --profile gpu-n --gpus 2` |
| Todos | `python src/main.py run --profile all` |

Dentro de um job, o perfil GPU só produz resultados `ok` se o backend CuPy e um
dispositivo CUDA estiverem visíveis. Caso contrário grava `gpu_unavailable`.
