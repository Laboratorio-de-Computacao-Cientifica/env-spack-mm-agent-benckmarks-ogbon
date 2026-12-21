# Relatorio individual — perfil gpu-1

Execucoes validas: 50

## Resumo estatistico

| Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |
|---:|---|---:|---:|---:|---:|---:|
| 1024 | float32 | 5 | 0.00034722 | 0.000340233 | 1.66226e-05 | 6195.47 |
| 1024 | float64 | 5 | 0.000602638 | 0.000607535 | 1.12333e-05 | 3564.47 |
| 2048 | float32 | 5 | 0.00158708 | 0.00158135 | 1.6319e-05 | 10825.7 |
| 2048 | float64 | 5 | 0.00296351 | 0.00296718 | 1.13853e-05 | 5797.21 |
| 4096 | float32 | 5 | 0.0116079 | 0.0116084 | 2.99187e-06 | 11840.1 |
| 4096 | float64 | 5 | 0.0224873 | 0.0224756 | 2.85719e-05 | 6111.85 |
| 512 | float32 | 5 | 0.000158057 | 0.000153246 | 1.03072e-05 | 1703.96 |
| 512 | float64 | 5 | 0.000247595 | 0.00024237 | 1.66479e-05 | 1087.82 |
| 8192 | float32 | 5 | 0.0798126 | 0.0797886 | 0.000512134 | 13776.6 |
| 8192 | float64 | 5 | 0.159733 | 0.159421 | 0.000663124 | 6883.54 |

## Validacao numerica

- Execucoes com validacao aprovada: 50/50
- Erro absoluto maximo observado: 4.639e-03

## Limitacoes

- Metricas de GPU so constam quando o backend GPU foi efetivamente usado.
- Tempo de multiplicacao e a metrica de comparacao; tempo total e separado.
