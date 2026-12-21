# Relatorio Consolidado — HPC Spark Matrix Benchmark

- Gerado em: 2026-12-21T20:08:03.541357+00:00
- Execucoes validas: 150
- Execucoes invalidas: 0
- Clusters: ['ogbon']

## 1. Infraestrutura

- Host: `login5` | Red Hat Enterprise Linux 8.8 (Ootpa)
- CPU: Intel(R) Xeon(R) Gold 6240 CPU @ 2.60GHz (72 CPUs logicas)
- Memoria: 385081 MB
- GPUs visiveis: 3
- Python 3.11.15, numpy 2.4.6, Spark 3.5.3, pyspark 3.5.3
- Slurm: 23.11.1-BullSequana.1.1 | particoes: ['gputestc', 'gpulongc', 'cpulongc']

## 2. Metodologia

- Operacao: C = A x B, matrizes quadradas N x N, float32/float64, semente fixa.
- Backend CPU: NumPy (BLAS subjacente). Backend GPU: CuPy (cuBLAS) quando disponivel.
- Tempo de multiplicacao e a metrica principal; tempo total e reportado a parte.
- Aquecimento separado e excluido das estatisticas.

## 3. Resultados individuais (estatisticas)

| Perfil | Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |
|---|---:|---|---:|---:|---:|---:|---:|
| cpu | 1024 | float32 | 5 | 0.00281218 | 0.00270837 | 0.000183045 | 766.172 |
| cpu | 1024 | float64 | 5 | 0.00615924 | 0.00601896 | 0.000514751 | 350.664 |
| cpu | 2048 | float32 | 5 | 0.0177794 | 0.0173762 | 0.00091287 | 968.298 |
| cpu | 2048 | float64 | 5 | 0.0396766 | 0.0351095 | 0.011005 | 453.428 |
| cpu | 4096 | float32 | 5 | 0.125219 | 0.124669 | 0.00352943 | 1098.28 |
| cpu | 4096 | float64 | 5 | 0.238517 | 0.239031 | 0.00438051 | 576.379 |
| cpu | 512 | float32 | 5 | 0.00063301 | 0.000616579 | 3.64015e-05 | 425.147 |
| cpu | 512 | float64 | 5 | 0.000974255 | 0.000970849 | 6.94948e-05 | 276.657 |
| cpu | 8192 | float32 | 5 | 1.00403 | 0.98385 | 0.0484596 | 1097.05 |
| cpu | 8192 | float64 | 5 | 1.75289 | 1.74829 | 0.0130565 | 627.284 |
| gpu-1 | 1024 | float32 | 5 | 0.00034722 | 0.000340233 | 1.66226e-05 | 6195.47 |
| gpu-1 | 1024 | float64 | 5 | 0.000602638 | 0.000607535 | 1.12333e-05 | 3564.47 |
| gpu-1 | 2048 | float32 | 5 | 0.00158708 | 0.00158135 | 1.6319e-05 | 10825.7 |
| gpu-1 | 2048 | float64 | 5 | 0.00296351 | 0.00296718 | 1.13853e-05 | 5797.21 |
| gpu-1 | 4096 | float32 | 5 | 0.0116079 | 0.0116084 | 2.99187e-06 | 11840.1 |
| gpu-1 | 4096 | float64 | 5 | 0.0224873 | 0.0224756 | 2.85719e-05 | 6111.85 |
| gpu-1 | 512 | float32 | 5 | 0.000158057 | 0.000153246 | 1.03072e-05 | 1703.96 |
| gpu-1 | 512 | float64 | 5 | 0.000247595 | 0.00024237 | 1.66479e-05 | 1087.82 |
| gpu-1 | 8192 | float32 | 5 | 0.0798126 | 0.0797886 | 0.000512134 | 13776.6 |
| gpu-1 | 8192 | float64 | 5 | 0.159733 | 0.159421 | 0.000663124 | 6883.54 |
| gpu-n | 1024 | float32 | 5 | 0.000596706 | 0.000564628 | 7.93002e-05 | 3644.76 |
| gpu-n | 1024 | float64 | 5 | 0.000652445 | 0.00064618 | 5.89985e-05 | 3312.52 |
| gpu-n | 2048 | float32 | 5 | 0.00100655 | 0.00100343 | 6.28608e-05 | 17119.1 |
| gpu-n | 2048 | float64 | 5 | 0.00164673 | 0.00164735 | 6.89941e-05 | 10446.9 |
| gpu-n | 4096 | float32 | 5 | 0.00439785 | 0.00439788 | 4.8288e-05 | 31254.4 |
| gpu-n | 4096 | float64 | 5 | 0.00844164 | 0.00852083 | 0.000186385 | 16287.6 |
| gpu-n | 512 | float32 | 5 | 0.000519672 | 0.000544556 | 4.08523e-05 | 519.187 |
| gpu-n | 512 | float64 | 5 | 0.000472266 | 0.00048689 | 2.4827e-05 | 569.686 |
| gpu-n | 8192 | float32 | 5 | 0.0311353 | 0.0311503 | 0.00035553 | 35317.6 |
| gpu-n | 8192 | float64 | 5 | 0.0554909 | 0.0553964 | 0.000200942 | 19814.5 |

## 4. Comparacao de desempenho

| Dimensao | Dtype | Perfil | Tempo medio (s) | Tempo CPU (s) | Speedup | Eficiencia |
|---:|---|---|---:|---:|---:|---:|
| 1024 | float32 | gpu-1 | 0.00034722 | 0.00281218 | 8.09912 | 8.09912 |
| 1024 | float32 | gpu-n | 0.000596706 | 0.00281218 | 4.71284 | 1.57095 |
| 1024 | float64 | gpu-1 | 0.000602638 | 0.00615924 | 10.2205 | 10.2205 |
| 1024 | float64 | gpu-n | 0.000652445 | 0.00615924 | 9.44024 | 3.14675 |
| 2048 | float32 | gpu-1 | 0.00158708 | 0.0177794 | 11.2026 | 11.2026 |
| 2048 | float32 | gpu-n | 0.00100655 | 0.0177794 | 17.6637 | 5.88792 |
| 2048 | float64 | gpu-1 | 0.00296351 | 0.0396766 | 13.3884 | 13.3884 |
| 2048 | float64 | gpu-n | 0.00164673 | 0.0396766 | 24.0941 | 8.03138 |
| 4096 | float32 | gpu-1 | 0.0116079 | 0.125219 | 10.7873 | 10.7873 |
| 4096 | float32 | gpu-n | 0.00439785 | 0.125219 | 28.4728 | 9.49093 |
| 4096 | float64 | gpu-1 | 0.0224873 | 0.238517 | 10.6067 | 10.6067 |
| 4096 | float64 | gpu-n | 0.00844164 | 0.238517 | 28.2548 | 9.41828 |
| 512 | float32 | gpu-1 | 0.000158057 | 0.00063301 | 4.00495 | 4.00495 |
| 512 | float32 | gpu-n | 0.000519672 | 0.00063301 | 1.2181 | 0.406032 |
| 512 | float64 | gpu-1 | 0.000247595 | 0.000974255 | 3.93487 | 3.93487 |
| 512 | float64 | gpu-n | 0.000472266 | 0.000974255 | 2.06294 | 0.687646 |
| 8192 | float32 | gpu-1 | 0.0798126 | 1.00403 | 12.5798 | 12.5798 |
| 8192 | float32 | gpu-n | 0.0311353 | 1.00403 | 32.2472 | 10.7491 |
| 8192 | float64 | gpu-1 | 0.159733 | 1.75289 | 10.9739 | 10.9739 |
| 8192 | float64 | gpu-n | 0.0554909 | 1.75289 | 31.5888 | 10.5296 |

## 5. Figuras

- `/home/cimatec/william.vianna/env-spack/env-spack-mm-agent-benckmarks-ogbon/reports/figures/execution_time_comparison.png`
- `/home/cimatec/william.vianna/env-spack/env-spack-mm-agent-benckmarks-ogbon/reports/figures/performance_gflops.png`
- `/home/cimatec/william.vianna/env-spack/env-spack-mm-agent-benckmarks-ogbon/reports/figures/speedup_comparison.png`
- `/home/cimatec/william.vianna/env-spack/env-spack-mm-agent-benckmarks-ogbon/reports/figures/execution_variability.png`
- `/home/cimatec/william.vianna/env-spack/env-spack-mm-agent-benckmarks-ogbon/reports/figures/memory_consumption.png`

## 6. Limitacoes

- **Execucao fora do Slurm**: nenhuma das 150 execucoes possui `job_id`; rodaram no no `login5`. O memorial (secao 8) exige Slurm para execucoes computacionalmente relevantes; estas medicoes sao indicativas e nao substituem um job em no de calculo.
- Nos das execucoes: login5.
- Resultados de um no compartilhado sao indicativos, nao janela controlada.
- Comparacoes entre clusters exigem identificacao de hardware/software.
- Onde nao houve backend GPU efetivo, nao ha resultados GPU.

