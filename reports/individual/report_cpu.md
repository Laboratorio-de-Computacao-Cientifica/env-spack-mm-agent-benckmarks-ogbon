# Relatorio individual — perfil cpu

Execucoes validas: 50

## Resumo estatistico

| Dimensao | Dtype | N | Tempo medio (s) | Mediana (s) | DP (s) | GFLOP/s medio |
|---:|---|---:|---:|---:|---:|---:|
| 1024 | float32 | 5 | 0.00281218 | 0.00270837 | 0.000183045 | 766.172 |
| 1024 | float64 | 5 | 0.00615924 | 0.00601896 | 0.000514751 | 350.664 |
| 2048 | float32 | 5 | 0.0177794 | 0.0173762 | 0.00091287 | 968.298 |
| 2048 | float64 | 5 | 0.0396766 | 0.0351095 | 0.011005 | 453.428 |
| 4096 | float32 | 5 | 0.125219 | 0.124669 | 0.00352943 | 1098.28 |
| 4096 | float64 | 5 | 0.238517 | 0.239031 | 0.00438051 | 576.379 |
| 512 | float32 | 5 | 0.00063301 | 0.000616579 | 3.64015e-05 | 425.147 |
| 512 | float64 | 5 | 0.000974255 | 0.000970849 | 6.94948e-05 | 276.657 |
| 8192 | float32 | 5 | 1.00403 | 0.98385 | 0.0484596 | 1097.05 |
| 8192 | float64 | 5 | 1.75289 | 1.74829 | 0.0130565 | 627.284 |

## Validacao numerica

- Execucoes com validacao aprovada: 50/50
- Erro absoluto maximo observado: 2.808e-03

## Limitacoes

- Metricas de GPU so constam quando o backend GPU foi efetivamente usado.
- Tempo de multiplicacao e a metrica de comparacao; tempo total e separado.
