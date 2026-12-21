# Relatorio individual — perfil gpu-n

Execucoes validas: 50

## Resumo estatistico

| Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |
|---:|---|---:|---:|---:|---:|---:|
| 1024 | float32 | 5 | 0.000596706 | 0.000564628 | 7.93002e-05 | 3644.76 |
| 1024 | float64 | 5 | 0.000652445 | 0.00064618 | 5.89985e-05 | 3312.52 |
| 2048 | float32 | 5 | 0.00100655 | 0.00100343 | 6.28608e-05 | 17119.1 |
| 2048 | float64 | 5 | 0.00164673 | 0.00164735 | 6.89941e-05 | 10446.9 |
| 4096 | float32 | 5 | 0.00439785 | 0.00439788 | 4.8288e-05 | 31254.4 |
| 4096 | float64 | 5 | 0.00844164 | 0.00852083 | 0.000186385 | 16287.6 |
| 512 | float32 | 5 | 0.000519672 | 0.000544556 | 4.08523e-05 | 519.187 |
| 512 | float64 | 5 | 0.000472266 | 0.00048689 | 2.4827e-05 | 569.686 |
| 8192 | float32 | 5 | 0.0311353 | 0.0311503 | 0.00035553 | 35317.6 |
| 8192 | float64 | 5 | 0.0554909 | 0.0553964 | 0.000200942 | 19814.5 |

## Validacao numerica

- Execucoes com validacao aprovada: 50/50
- Erro absoluto maximo observado: 4.639e-03

## Limitacoes

- Metricas de GPU so constam quando o backend GPU foi efetivamente usado.
- Tempo de multiplicacao e a metrica de comparacao; tempo total e separado.
