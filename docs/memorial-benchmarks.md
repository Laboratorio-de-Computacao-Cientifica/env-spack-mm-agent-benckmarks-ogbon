# PROMPT MESTRE — HPC SPARK MATRIX BENCHMARK
## Benchmark de Multiplicação de Matrizes Densas em Cluster HPC utilizando Apache Spark e Slurm

**Versão:** 1.0  
**Categoria:** HPC / Computação Paralela / Benchmark / CPU / GPU  
**Objetivo:** Desenvolvimento de uma aplicação reproduzível para avaliação comparativa de desempenho computacional.

---

# 1. CONTEXTO E OBJETIVO GERAL

Desenvolver uma aplicação de benchmark computacional para avaliar o desempenho da multiplicação de matrizes densas em um ambiente HPC (High Performance Computing), utilizando Apache Spark para processamento distribuído e Slurm como gerenciador de recursos e escalonador de tarefas.

O projeto será executado em um cluster HPC cuja configuração é diferente de qualquer infraestrutura anteriormente utilizada.

Portanto, a aplicação deverá ser independente de fabricante, arquitetura, quantidade de nós, quantidade de GPUs, sistema operacional e configuração específica do cluster.

O desenvolvimento deverá começar obrigatoriamente pela descoberta da infraestrutura existente.

O objetivo é construir uma aplicação que permita:

1. Identificar automaticamente os recursos computacionais disponíveis.
2. Configurar o ambiente Spark de acordo com a infraestrutura encontrada.
3. Submeter os experimentos utilizando Slurm.
4. Executar multiplicação de matrizes densas em CPU.
5. Executar multiplicação de matrizes densas utilizando uma GPU.
6. Executar multiplicação de matrizes densas utilizando múltiplas GPUs, quando disponíveis.
7. Coletar métricas de desempenho e utilização dos recursos.
8. Avaliar escalabilidade e eficiência computacional.
9. Consolidar os resultados experimentais.
10. Gerar relatórios técnicos individuais e comparativos.
11. Permitir a reprodução dos experimentos em outros clusters HPC.

O resultado deverá ser um projeto científico e computacional reproduzível, com código organizado, documentação técnica, evidências de execução e relatórios profissionais.

# 2. DIRETRIZES OBRIGATÓRIAS PARA O AGENTE DE IMPLEMENTAÇÃO

Atue como engenheiro de software especializado em:

- High Performance Computing.
- Computação paralela e distribuída.
- Apache Spark.
- Slurm.
- Programação de GPUs.
- CUDA.
- Álgebra linear computacional.
- Instrumentação e análise de desempenho.
- Engenharia de software científico.
- Automação e geração de relatórios.

## 2.1 Regras de desenvolvimento

1. Antes de implementar, inspecione a estrutura existente do workspace.
2. Não faça varreduras indiscriminadas no workspace.
3. Leia somente os arquivos necessários para compreender o projeto.
4. Não presuma configurações da infraestrutura.
5. Não codifique nomes fixos de nós, partições ou caminhos específicos.
6. Não altere configurações globais do cluster.
7. Não instale pacotes globalmente sem autorização.
8. Não execute experimentos pesados no nó de login.
9. Utilize o Slurm para todas as execuções computacionalmente relevantes.
10. Respeite as políticas de utilização do cluster.
11. Preserve os resultados de experimentos anteriores.
12. Não invente resultados, métricas ou evidências.
13. Não apresente uma execução em CPU como execução em GPU.
14. Não considere a simples alocação de GPU como prova de utilização efetiva.
15. Documente todas as decisões técnicas relevantes.
16. Atualize continuamente README.md e HANDOFF.md.
17. Atualize o .gitignore durante a implementação.
18. Execute testes antes de considerar uma funcionalidade concluída.
19. Utilize Git para acompanhar as modificações.
20. Não execute commit ou push sem autorização explícita.

## 2.2 Estratégia de trabalho

Adote desenvolvimento incremental, com etapas verificáveis.

Antes de cada etapa, informe:

- Objetivo.
- Arquivos envolvidos.
- Dependências.
- Recursos computacionais necessários.
- Alterações previstas.
- Critérios de conclusão.

Depois de cada etapa:

- Execute testes pertinentes.
- Apresente evidências.
- Atualize HANDOFF.md.
- Atualize README.md quando necessário.
- Registre problemas identificados.
- Informe as próximas ações.

Não avance silenciosamente sobre decisões arquiteturais importantes.

# 3. PORTABILIDADE ENTRE CLUSTERS HPC

## 3.1 Princípio fundamental

O projeto deverá ser independente da configuração específica do cluster.

É proibido assumir previamente:

- Quantidade de nós.
- Nomes dos nós.
- Quantidade de CPUs.
- Quantidade de GPUs.
- Modelos de processadores.
- Modelos de aceleradores.
- Memória RAM.
- Partições Slurm.
- Sistema operacional.
- Versões de Java.
- Versões de Python.
- Versões do Spark.
- Versões de CUDA.
- Existência do Spack.
- Existência do Environment Modules.
- Existência de Conda.
- Caminhos de instalação.
- Topologia de rede.
- Existência de armazenamento compartilhado.
- Modalidade de execução do Spark.

Todas essas características deverão ser descobertas no próprio ambiente.

## 3.2 Camada de descoberta

Desenvolva um módulo responsável pelo reconhecimento da infraestrutura.

Identifique:

### Hardware

- Arquitetura dos processadores.
- Fabricante e modelo das CPUs.
- Quantidade de sockets.
- Quantidade de núcleos.
- Quantidade de threads.
- Frequências disponíveis, quando acessíveis.
- Memória RAM.
- Modelos das GPUs.
- Quantidade de GPUs.
- Memória de cada GPU.
- Recursos de interconexão.
- Armazenamento disponível.

### Software

- Sistema operacional.
- Versão do kernel.
- Versão do Slurm.
- Versão do Java.
- Versão do Python.
- Versão do Apache Spark.
- Versão do CUDA.
- Driver NVIDIA.
- Bibliotecas de álgebra linear.
- Compiladores.
- Gerenciadores de pacotes.
- Ambientes de módulos.

### Gerenciamento HPC

- Partições disponíveis.
- Nós associados às partições.
- Limites de tempo.
- Limites de memória.
- Quantidade máxima de CPUs.
- Recursos GPU disponíveis.
- Políticas de alocação.
- Recursos de armazenamento.
- Possibilidades de comunicação entre nós.

Utilize comandos compatíveis com o ambiente encontrado, como:

```bash
hostname
uname -a
cat /etc/os-release
lscpu
free -h
lsblk
df -h

sinfo
scontrol show nodes
scontrol show partitions
squeue
sacct

nvidia-smi
nvcc --version

java -version
python3 --version

spack find
module avail
```

Os comandos devem ser executados somente quando disponíveis e autorizados.

Não presuma que todos estarão instalados.

## 3.3 Relatório de infraestrutura

Gerar obrigatoriamente:

`reports/infrastructure/infrastructure_report.md`

O relatório deverá conter:

1. Identificação do cluster.
2. Data do diagnóstico.
3. Topologia computacional.
4. Identificação dos nós.
5. Características das CPUs.
6. Características das GPUs.
7. Memória disponível.
8. Características de armazenamento.
9. Recursos de rede identificados.
10. Configuração do Slurm.
11. Partições disponíveis.
12. Software instalado.
13. Versões identificadas.
14. Gerenciadores de ambientes.
15. Compatibilidade do Spark.
16. Compatibilidade CUDA, quando aplicável.
17. Limitações identificadas.
18. Dependências ausentes.
19. Recomendações técnicas.
20. Evidências dos comandos utilizados.

Gerar também dados estruturados em JSON.

Não registrar informações não verificadas como se fossem fatos.

# 4. ARQUITETURA ADAPTATIVA

A aplicação deverá separar as configurações específicas do cluster do núcleo de processamento.

A arquitetura deverá possuir os seguintes componentes:

1. Descoberta da infraestrutura.
2. Gerenciamento das configurações.
3. Geração das matrizes.
4. Distribuição dos dados.
5. Execução da multiplicação.
6. Gerenciamento Spark.
7. Integração Slurm.
8. Backend CPU.
9. Backend GPU.
10. Coleta de métricas.
11. Persistência dos resultados.
12. Consolidação dos experimentos.
13. Geração de gráficos.
14. Geração dos relatórios.

## 4.1 Configurações externas

Utilize arquivos YAML para armazenar as configurações:

```text
config/
├── hardware.yaml
├── slurm.yaml
├── spark.yaml
├── benchmark.yaml
└── report.yaml
```

Esses arquivos deverão ser preenchidos ou adaptados a partir do diagnóstico.

Não codifique parâmetros específicos do cluster diretamente nos módulos Python.

## 4.2 Separação entre configuração e implementação

A mudança de cluster deverá exigir preferencialmente:

- Novo diagnóstico.
- Atualização dos arquivos YAML.
- Ajustes nos scripts de submissão, quando necessários.
- Validação de compatibilidade.

A mudança de infraestrutura não deverá exigir a reescrita do núcleo matemático, dos módulos estatísticos ou dos geradores de relatórios.

# 5. ARQUITETURA COMPUTACIONAL E APACHE SPARK

O Apache Spark será utilizado como tecnologia de orquestração e processamento distribuído.

A modalidade de execução deverá ser escolhida após o diagnóstico.

Avalie as alternativas:

- Spark Standalone dentro da alocação Slurm.
- Spark em modo de execução compatível com o cluster.
- Integração com outros mecanismos de gerenciamento, quando tecnicamente justificada.

A decisão deverá considerar:

- Topologia do cluster.
- Disponibilidade de armazenamento compartilhado.
- Comunicação entre nós.
- Recursos concedidos pelo Slurm.
- Compatibilidade de versões.
- Políticas de execução.
- Disponibilidade de rede.

Documente a decisão arquitetural em:

`docs/architecture.md`

## 5.1 Configuração Spark

Configure conforme necessário:

- JAVA_HOME.
- SPARK_HOME.
- PYSPARK_PYTHON.
- Memória do driver.
- Memória dos executores.
- Quantidade de executores.
- Cores por executor.
- Paralelismo.
- Portas de comunicação.
- Endereços dos serviços.
- Recursos GPU.
- Configurações de distribuição.

As configurações deverão respeitar os recursos efetivamente alocados pelo Slurm.

## 5.2 Consideração importante sobre GPU

O Apache Spark não executa automaticamente multiplicação de matrizes em GPU apenas porque o nó possui aceleradores.

A implementação deverá demonstrar explicitamente como a operação matemática será encaminhada para os dispositivos GPU.

Avalie:

- RAPIDS Accelerator for Apache Spark.
- CUDA.
- cuBLAS.
- CuPy.
- Outras bibliotecas compatíveis.

Verifique a compatibilidade das operações com o mecanismo selecionado.

Caso o Spark não suporte diretamente a operação necessária, desenvolva uma integração explícita com bibliotecas CUDA.

A orquestração do experimento deverá continuar integrada ao Spark e ao Slurm.

Não apresente uma execução CPU como execução GPU.

Documente claramente:

- Onde ocorre a multiplicação.
- Onde ocorre a distribuição.
- Como os dados chegam à GPU.
- Como os resultados retornam.
- Como os dispositivos são selecionados.
- Como a utilização efetiva é comprovada.

# 6. OPERAÇÃO MATEMÁTICA

A operação principal será:

A(m × n) × B(n × p) = C(m × p)

Para os experimentos iniciais, priorize matrizes quadradas:

A(N × N) × B(N × N) = C(N × N)

Onde:

- A representa a primeira matriz.
- B representa a segunda matriz.
- C representa a matriz resultante.
- N representa a dimensão.

## 6.1 Precisão numérica

Implementar inicialmente:

- Float32.
- Float64.

Cada experimento deverá registrar o tipo numérico utilizado.

Resultados de diferentes precisões deverão ser identificados separadamente.

## 6.2 Geração das matrizes

A geração deverá utilizar sementes controladas.

Registrar:

- Dimensão.
- Tipo numérico.
- Semente.
- Método de geração.
- Quantidade de elementos.
- Volume estimado de memória.
- Identificador dos dados gerados.

## 6.3 Validação matemática

Utilizar NumPy como referência independente para dimensões que possam ser validadas dentro dos recursos disponíveis.

Implementar:

- Erro absoluto máximo.
- Erro relativo.
- Tolerância numérica.
- Verificação de dimensões.
- Verificação de valores inválidos.
- Status de validação.

Não validar apenas a existência do resultado.

Para dimensões grandes, documentar uma estratégia de validação independente que não exija armazenar duas cópias completas de todas as matrizes.

# 7. PLANEJAMENTO DOS EXPERIMENTOS

Os experimentos deverão ser definidos dinamicamente de acordo com os recursos disponíveis.

## 7.1 Perfis experimentais

### EXP-CPU

Execução sem utilização de GPU.

### EXP-GPU-1

Execução utilizando uma GPU.

### EXP-GPU-N

Execução utilizando múltiplas GPUs.

A quantidade de GPUs deverá ser parametrizável.

Se o cluster não possuir GPUs, os perfis correspondentes deverão ser identificados como indisponíveis.

Não gere resultados fictícios.

## 7.2 Matriz experimental

Utilize inicialmente dimensões parametrizáveis.

Exemplo:

| Identificador | Dimensão | Perfil |
|---|---:|---|
| TEST-001 | 512 | CPU |
| TEST-002 | 1024 | CPU |
| TEST-003 | 2048 | CPU |
| TEST-004 | 4096 | CPU |
| TEST-005 | 8192 | CPU |
| TEST-006 | 512 | GPU-1 |
| TEST-007 | 1024 | GPU-1 |
| TEST-008 | 2048 | GPU-1 |
| TEST-009 | 4096 | GPU-1 |
| TEST-010 | 8192 | GPU-1 |
| TEST-011 | 512 | GPU-N |
| TEST-012 | 1024 | GPU-N |
| TEST-013 | 2048 | GPU-N |
| TEST-014 | 4096 | GPU-N |
| TEST-015 | 8192 | GPU-N |

As dimensões são exemplos iniciais.

A matriz experimental deverá ser ajustada após o diagnóstico de memória e capacidade computacional.

Não execute experimentos que excedam os recursos disponíveis.

## 7.3 Repetições

Cada configuração deverá ser executada pelo menos cinco vezes, após uma execução de aquecimento.

Diferencie:

- Inicialização do Spark.
- Geração das matrizes.
- Distribuição dos dados.
- Transferência para GPU.
- Multiplicação.
- Transferência dos resultados.
- Validação.
- Tempo total.

O tempo de multiplicação deverá ser a principal métrica de comparação computacional.

O tempo total deverá ser apresentado separadamente.

Registre a quantidade de repetições válidas.

## 7.4 Controle experimental

Sempre que possível:

- Utilize os mesmos dados de entrada.
- Controle as sementes.
- Utilize as mesmas dimensões.
- Mantenha os parâmetros numéricos equivalentes.
- Evite execuções simultâneas que interfiram no benchmark.
- Registre a carga do ambiente.
- Identifique execuções de aquecimento.
- Registre eventuais condições anormais.

# 8. INTEGRAÇÃO COM SLURM

Todas as execuções relevantes deverão ser submetidas por Slurm.

Crie scripts independentes e parametrizáveis.

Estrutura sugerida:

```text
slurm/
├── benchmark_cpu.sbatch
├── benchmark_gpu_1.sbatch
├── benchmark_gpu_n.sbatch
└── benchmark_all.sbatch
```

Os scripts deverão adaptar-se à infraestrutura identificada.

## 8.1 Requisitos

- Partição correta.
- Quantidade de CPUs.
- Quantidade de GPUs.
- Memória.
- Tempo máximo.
- Diretório de execução.
- Ambiente de software.
- Inicialização Spark.
- Execução do benchmark.
- Coleta de métricas.
- Finalização dos serviços.
- Registro dos logs.

Não invente nomes de partições.

Não presuma que o cluster permite solicitar GPUs por meio de uma diretiva específica sem verificar a configuração do Slurm.

## 8.2 Gerenciamento

Disponibilize comandos documentados para:

```bash
sbatch slurm/benchmark_cpu.sbatch
```

E equivalentes para os demais perfis.

Permita acompanhar os trabalhos utilizando:

```bash
squeue -u "$USER"
sacct -j JOB_ID
```

A aplicação deverá controlar a submissão para evitar sobrecarga desnecessária do cluster.

# 9. COLETA DE MÉTRICAS

A instrumentação deverá ser implementada desde as primeiras versões.

## 9.1 CPU

Registrar:

- Modelo.
- Utilização média.
- Utilização máxima.
- Quantidade de CPUs utilizadas.
- Threads.
- Memória utilizada.
- Pico de memória.
- Tempo de CPU.

## 9.2 GPU

Registrar individualmente cada GPU:

- Modelo.
- Identificador.
- Utilização média.
- Utilização máxima.
- Memória utilizada.
- Pico de memória.
- Temperatura.
- Consumo energético, quando disponível.
- Tempo de processamento no dispositivo.

Na execução com múltiplas GPUs, deverá ser comprovada a utilização efetiva de cada dispositivo.

## 9.3 Execução

Registrar:

- Identificador do experimento.
- Identificador da execução.
- Cluster.
- Nó ou nós utilizados.
- Job ID Slurm.
- Data e hora.
- Tempo total.
- Tempo Spark.
- Tempo de multiplicação.
- Tempo de transferência.
- Dimensão.
- Tipo numérico.
- CPUs.
- GPUs.
- Memória.
- Status.
- Mensagens de erro.

## 9.4 Métricas de desempenho

Quantidade aproximada de operações para matrizes quadradas:

FLOPs = 2 × N³

Desempenho:

GFLOPS = FLOPs / (tempo_segundos × 10⁹)

Speedup:

Speedup = Tempo_CPU / Tempo_GPU

Eficiência paralela:

Eficiência = Speedup / Número_de_GPUs

Identifique as limitações dessas métricas quando as arquiteturas e condições experimentais forem diferentes.

Calcule:

- Média.
- Mediana.
- Desvio padrão.
- Mínimo.
- Máximo.
- Coeficiente de variação.

Não misture resultados de diferentes dimensões, precisões ou condições experimentais sem identificá-los.

# 10. PERSISTÊNCIA DOS RESULTADOS

Os dados deverão ser armazenados de forma estruturada.

Estrutura:

```text
results/
├── raw/
│   ├── EXP-CPU/
│   ├── EXP-GPU-1/
│   └── EXP-GPU-N/
│
├── processed/
│   ├── benchmark_results.csv
│   ├── benchmark_results.json
│   └── benchmark_statistics.csv
│
├── consolidated/
│   ├── consolidated_results.csv
│   ├── consolidated_results.json
│   ├── consolidated_statistics.csv
│   └── consolidated_metadata.json
│
└── logs/
    ├── spark/
    ├── slurm/
    └── application/
```

## 10.1 Resultados brutos

Preservar os resultados originais.

Cada execução deverá possuir identificador único.

Não sobrescrever resultados anteriores.

## 10.2 Resultados processados

Gerar CSV e JSON com os resultados individuais e estatísticas.

## 10.3 Metadados

Registrar informações suficientes para reproduzir e interpretar cada execução.

Os metadados deverão identificar a infraestrutura, versões de software e configurações efetivamente utilizadas.

# 11. CONSOLIDAÇÃO DOS EXPERIMENTOS

Desenvolver um módulo:

`src/analysis/consolidate.py`

Responsável por:

1. Localizar resultados.
2. Validar arquivos.
3. Identificar campos obrigatórios.
4. Identificar duplicidades.
5. Separar execuções válidas e inválidas.
6. Calcular estatísticas.
7. Calcular GFLOPS.
8. Calcular speedup.
9. Calcular eficiência.
10. Consolidar CSV.
11. Consolidar JSON.
12. Gerar metadados.
13. Gerar gráficos.
14. Gerar relatórios individuais.
15. Gerar relatório consolidado.

O processo deverá ser idempotente: executar novamente a consolidação não poderá modificar os dados brutos nem duplicar resultados.

Não misturar resultados de clusters diferentes sem identificação explícita.

Quando houver resultados de clusters diferentes, permitir análises comparativas separadas por infraestrutura e configurações equivalentes.

# 12. RELATÓRIOS INDIVIDUAIS

Gerar:

```text
reports/
└── individual/
    ├── report_cpu.md
    ├── report_gpu_1.md
    └── report_gpu_n.md
```

Cada relatório deverá apresentar:

1. Identificação do experimento.
2. Objetivo.
3. Identificação do cluster.
4. Hardware utilizado.
5. Software utilizado.
6. Configuração Spark.
7. Configuração Slurm.
8. Metodologia.
9. Dimensões.
10. Precisão numérica.
11. Quantidade de repetições.
12. Resultados individuais.
13. Média e mediana.
14. Desvio padrão.
15. GFLOPS.
16. Utilização de recursos.
17. Memória.
18. Gráficos.
19. Validação numérica.
20. Limitações.
21. Conclusão técnica.

Os relatórios deverão ser gerados automaticamente com base nos resultados reais.

# 13. RELATÓRIO CONSOLIDADO

Gerar obrigatoriamente:

`reports/consolidated/consolidated_report.md`

Este será o principal documento de apresentação dos resultados.

Estrutura obrigatória:

## 13.1 Capa e identificação

- Nome do projeto.
- Versão.
- Data de geração.
- Identificação do cluster.
- Responsável pela execução.
- Ambiente computacional.
- Versões dos softwares.

## 13.2 Resumo executivo

Apresentar:

- Objetivo do benchmark.
- Configurações avaliadas.
- Principais resultados.
- Melhor configuração observada.
- Principais conclusões.

Não apresentar conclusões antes da existência de resultados reais.

## 13.3 Objetivos

Apresentar objetivos gerais e específicos.

## 13.4 Infraestrutura

Descrever:

- Topologia.
- Nós.
- CPUs.
- GPUs.
- Memória.
- Armazenamento.
- Rede.
- Slurm.
- Spark.
- Software utilizado.

## 13.5 Metodologia

Descrever:

- Operação matemática.
- Estratégia de paralelização.
- Distribuição de dados.
- Backend CPU.
- Backend GPU.
- Configuração Spark.
- Configuração Slurm.
- Repetições.
- Aquecimento.
- Instrumentação.
- Metodologia estatística.

## 13.6 Matriz experimental

Apresentar todas as configurações, dimensões, repetições previstas e realizadas.

## 13.7 Resultados individuais

Apresentar os resultados CPU, GPU-1 e GPU-N.

## 13.8 Comparação de desempenho

Incluir tabelas comparativas de:

- Tempo médio.
- Mediana.
- Desvio padrão.
- GFLOPS.
- Speedup.
- Eficiência paralela.
- Utilização de CPU.
- Utilização de GPU.
- Memória consumida.

## 13.9 Análise gráfica

Gerar:

1. Tempo de execução por dimensão.
2. Desempenho GFLOPS por dimensão.
3. Speedup em relação à CPU.
4. Comparação GPU-1 versus GPU-N.
5. Eficiência paralela.
6. Utilização das GPUs.
7. Consumo de memória.
8. Variabilidade entre execuções.

Todos os gráficos deverão possuir título, legenda, eixos, unidades e identificação das configurações.

## 13.10 Análise de escalabilidade

Discutir:

- Comportamento com aumento das matrizes.
- Efeito da quantidade de GPUs.
- Custo de comunicação.
- Transferência de dados.
- Inicialização Spark.
- Distribuição de tarefas.
- Gargalos de memória.
- Limitações de paralelização.

## 13.11 Análise de utilização de GPU

Apresentar evidências de que os dispositivos foram efetivamente utilizados.

## 13.12 Validação numérica

Apresentar erros observados e resultados de validação.

## 13.13 Limitações experimentais

Registrar limitações de hardware, software, metodologia e instrumentação.

## 13.14 Conclusões

Apresentar conclusões fundamentadas exclusivamente nos resultados medidos.

## 13.15 Recomendações

Indicar oportunidades de otimização.

## 13.16 Reprodutibilidade

Apresentar:

- Comandos.
- Parâmetros.
- Configurações.
- Dependências.
- Scripts.
- Procedimentos de reprodução.

## 13.17 Apêndices

Referenciar:

- Relatórios individuais.
- Dados brutos.
- CSV.
- JSON.
- Logs.
- Configurações.
- Evidências.

# 14. GRÁFICOS E VISUALIZAÇÕES

Utilize Python e Matplotlib ou ferramenta equivalente.

Armazenar em:

`reports/figures/`

Nomes sugeridos:

```text
execution_time_comparison.png
performance_gflops.png
speedup_comparison.png
gpu_scalability.png
gpu_utilization.png
memory_consumption.png
execution_variability.png
```

Não utilize dados fictícios.

Não apresente gráficos sem amostras suficientes.

Os gráficos deverão ser incorporados ao relatório consolidado.

# 15. INTERFACE DE EXECUÇÃO

Desenvolver uma CLI para controlar a aplicação.

Exemplos:

```bash
# Diagnóstico
python3 main.py diagnose

# Validar configurações
python3 main.py validate-config

# Executar perfil CPU
python3 main.py run --profile cpu

# Executar com uma GPU
python3 main.py run --profile gpu1

# Executar com múltiplas GPUs
python3 main.py run --profile gpu-n --gpus 2

# Executar todas as configurações disponíveis
python3 main.py run --profile all

# Consultar experimentos
python3 main.py status

# Consolidar resultados
python3 main.py consolidate

# Gerar relatórios
python3 main.py report

# Executar testes
python3 main.py test
```

Os comandos são referências de interface. Implemente-os de acordo com a arquitetura adotada.

A CLI deverá possuir:

- Mensagens claras.
- Validação de parâmetros.
- Tratamento de erros.
- Códigos de retorno.
- Logs.
- Ajuda integrada.
- Identificação das configurações disponíveis.

A submissão de experimentos deverá respeitar as políticas do Slurm.

# 16. ESTRUTURA DO PROJETO

Adote a seguinte organização:

```text
hpc-spark-matrix-benchmark/
│
├── README.md
├── HANDOFF.md
├── .gitignore
├── pyproject.toml
├── requirements.txt
│
├── config/
│   ├── hardware.yaml
│   ├── slurm.yaml
│   ├── spark.yaml
│   ├── benchmark.yaml
│   └── report.yaml
│
├── src/
│   ├── main.py
│   │
│   ├── discovery/
│   │   ├── hardware.py
│   │   ├── software.py
│   │   └── infrastructure.py
│   │
│   ├── benchmark/
│   │   ├── matrix_generator.py
│   │   ├── matrix_multiplication.py
│   │   ├── cpu_backend.py
│   │   ├── gpu_backend.py
│   │   └── validation.py
│   │
│   ├── spark/
│   │   ├── spark_manager.py
│   │   └── spark_config.py
│   │
│   ├── slurm/
│   │   └── slurm_manager.py
│   │
│   ├── metrics/
│   │   ├── cpu_metrics.py
│   │   ├── gpu_metrics.py
│   │   └── execution_metrics.py
│   │
│   ├── analysis/
│   │   ├── statistics.py
│   │   ├── consolidate.py
│   │   └── plots.py
│   │
│   └── reports/
│       ├── infrastructure_report.py
│       ├── individual_report.py
│       └── consolidated_report.py
│
├── slurm/
│   ├── benchmark_cpu.sbatch
│   ├── benchmark_gpu_1.sbatch
│   ├── benchmark_gpu_n.sbatch
│   └── benchmark_all.sbatch
│
├── scripts/
│   ├── diagnose.sh
│   ├── setup_environment.sh
│   ├── run_benchmark.sh
│   ├── consolidate.sh
│   └── generate_reports.sh
│
├── tests/
│   ├── test_discovery.py
│   ├── test_matrix_generator.py
│   ├── test_matrix_multiplication.py
│   ├── test_validation.py
│   ├── test_statistics.py
│   └── test_consolidation.py
│
├── results/
│   ├── raw/
│   ├── processed/
│   ├── consolidated/
│   └── logs/
│
├── reports/
│   ├── infrastructure/
│   ├── individual/
│   ├── consolidated/
│   └── figures/
│
└── docs/
    ├── architecture.md
    ├── methodology.md
    ├── execution_guide.md
    ├── metrics.md
    └── troubleshooting.md
```

A estrutura poderá ser adaptada tecnicamente, desde que as responsabilidades sejam preservadas.

Não crie arquivos vazios apenas para preencher diretórios.

# 17. README.md

O README.md será o documento principal de apresentação do projeto.

Estrutura obrigatória:

1. Visão geral.
2. Objetivos.
3. Arquitetura.
4. Infraestrutura necessária.
5. Tecnologias.
6. Organização dos diretórios.
7. Pré-requisitos.
8. Diagnóstico da infraestrutura.
9. Configuração do ambiente.
10. Configuração do Spark.
11. Configuração do Slurm.
12. Configuração CPU/GPU.
13. Execução dos benchmarks.
14. Parâmetros experimentais.
15. Coleta de métricas.
16. Consolidação.
17. Geração dos relatórios.
18. Interpretação dos resultados.
19. Testes.
20. Reprodutibilidade.
21. Limitações.
22. Solução de problemas.
23. Referências.

O README deverá permitir que outro pesquisador compreenda, configure e execute o projeto sem depender do autor original.

Não documente como funcionalidade disponível aquilo que ainda não foi implementado.

# 18. HANDOFF.md

O HANDOFF.md será utilizado para transferir o contexto entre sessões e agentes.

Deverá ser atualizado durante todo o desenvolvimento.

Estrutura obrigatória:

```markdown
# HANDOFF — HPC Spark Matrix Benchmark

## 1. Estado atual do projeto

## 2. Objetivo geral

## 3. Infraestrutura identificada

## 4. Ambiente de desenvolvimento

## 5. Arquitetura implementada

## 6. Arquivos criados

## 7. Arquivos modificados

## 8. Etapas concluídas

## 9. Testes realizados

## 10. Resultados obtidos

## 11. Experimentos executados

## 12. Problemas identificados

## 13. Decisões técnicas

## 14. Pendências

## 15. Próximas ações

## 16. Comandos importantes

## 17. Cuidados para continuidade
```

O documento deverá refletir o estado real do projeto.

Não considere uma funcionalidade concluída apenas porque o código foi escrito.

Registre evidências de testes e validações.

Ao finalizar cada sessão, atualize o HANDOFF.md.

# 19. ATUALIZAÇÃO DO .gitignore

Crie ou atualize o .gitignore.

Considere:

```gitignore
# Python
__pycache__/
*.py[cod]
*.egg-info/
.pytest_cache/
.mypy_cache/
.ruff_cache/

# Ambientes virtuais
.venv/
venv/
env/

# IDE
.vscode/
.idea/

# Sistema operacional
.DS_Store
Thumbs.db

# Logs
*.log

# Temporários
*.tmp
*.swp
*.bak
*.pid

# Spark
spark-warehouse/
metastore_db/
derby.log/
artifacts/

# Dados experimentais volumosos
results/raw/*
results/logs/*

# Matrizes binárias
*.npy
*.npz
*.bin

# Configurações locais
.env
.env.*
!.env.example

# Slurm
slurm-*.out
slurm-*.err
```

IMPORTANTE:

Não ignore indiscriminadamente todos os resultados.

Preserve:

- Relatórios finais selecionados.
- Metadados.
- Documentação.
- Configurações de exemplo.
- Scripts.
- Testes.
- Estrutura de diretórios.

Os dados brutos volumosos deverão permanecer fora do Git.

Utilize `.gitkeep` somente quando necessário.

# 20. TESTES AUTOMATIZADOS

Implemente testes para:

- Descoberta de infraestrutura.
- Leitura de configurações.
- Geração de matrizes.
- Multiplicação.
- Precisão numérica.
- Validação.
- Cálculo de GFLOPS.
- Speedup.
- Eficiência.
- Estatísticas.
- Consolidação CSV.
- Consolidação JSON.
- Metadados.
- Geração de gráficos.
- Geração de relatórios.
- Identificação de execuções inválidas.

Os testes unitários deverão ser executáveis sem GPU.

Os testes de integração com Spark, Slurm e CUDA deverão ser identificados separadamente.

Utilize dados pequenos e controlados nos testes automatizados.

# 21. CONTROLE DE QUALIDADE CIENTÍFICA

Antes de gerar o relatório consolidado, verifique:

1. Integridade dos dados.
2. Identificadores únicos.
3. Compatibilidade de dimensões.
4. Precisão numérica.
5. Quantidade de repetições.
6. Validação matemática.
7. Medições de CPU.
8. Medições de GPU.
9. Evidência de utilização das GPUs.
10. Cálculos estatísticos.
11. Consistência dos gráficos.
12. Identificação da infraestrutura.

Diferencie claramente:

- Tempo de processamento.
- Tempo de inicialização.
- Tempo de comunicação.
- Tempo de transferência.
- Tempo total.

Não compare apenas o tempo total quando houver diferenças significativas nos custos de inicialização.

Apresente as limitações que possam afetar a validade das comparações.

Não compare diretamente resultados de clusters diferentes sem considerar arquitetura, software, recursos alocados e condições experimentais.

# 22. FASES DE DESENVOLVIMENTO

A implementação deverá seguir as fases abaixo.

## FASE 1 — Diagnóstico da infraestrutura

Objetivo:

Identificar os recursos efetivamente disponíveis.

Entregas:

- infrastructure_report.md.
- Inventário de hardware.
- Inventário de software.
- Diagnóstico Slurm.
- Diagnóstico Spark.
- Identificação das possibilidades de GPU.
- Lista de limitações.

## FASE 2 — Projeto da arquitetura

Objetivo:

Definir a arquitetura compatível com o cluster.

Entregas:

- architecture.md.
- Diagrama arquitetural.
- Decisões técnicas.
- Configurações iniciais.
- Estratégia Spark/Slurm.

## FASE 3 — Núcleo matemático

Objetivo:

Implementar a geração e multiplicação de matrizes.

Entregas:

- Gerador.
- Backend CPU.
- Backend GPU, quando disponível.
- Validação numérica.
- Testes unitários.

## FASE 4 — Integração Spark

Objetivo:

Implementar a orquestração e distribuição.

Entregas:

- Configuração Spark.
- Gerenciamento de executores.
- Execução funcional.
- Logs.
- Evidências.

## FASE 5 — Integração Slurm

Objetivo:

Implementar a submissão e gerenciamento dos experimentos.

Entregas:

- Scripts SBATCH.
- Execução CPU.
- Execução GPU-1, quando disponível.
- Execução GPU-N, quando disponível.

## FASE 6 — Instrumentação

Objetivo:

Implementar a coleta de métricas.

Entregas:

- Coleta CPU.
- Coleta GPU.
- Métricas de execução.
- CSV.
- JSON.
- Metadados.

## FASE 7 — Experimentos

Objetivo:

Executar a matriz experimental.

Entregas:

- Resultados brutos.
- Logs.
- Repetições.
- Evidências.
- Relatórios individuais.

## FASE 8 — Consolidação

Objetivo:

Consolidar os resultados.

Entregas:

- consolidated_results.csv.
- consolidated_results.json.
- consolidated_statistics.csv.
- consolidated_metadata.json.
- Gráficos.

## FASE 9 — Relatórios

Objetivo:

Produzir documentação dos resultados.

Entregas:

- report_cpu.md.
- report_gpu_1.md.
- report_gpu_n.md.
- consolidated_report.md.

## FASE 10 — Encerramento

Objetivo:

Garantir a qualidade e reprodutibilidade do projeto.

Entregas:

- README.md.
- HANDOFF.md.
- .gitignore.
- Testes.
- Documentação.
- Revisão Git.
- Relatório final.

# 23. CRITÉRIOS DE ACEITAÇÃO

O projeto deverá possuir os seguintes critérios verificáveis:

- [ ] Diagnóstico da infraestrutura concluído.
- [ ] Topologia HPC documentada.
- [ ] Configurações externas implementadas.
- [ ] Portabilidade arquitetural demonstrada.
- [ ] Ambiente Spark configurado.
- [ ] Integração Slurm funcional.
- [ ] Multiplicação CPU validada.
- [ ] Multiplicação GPU validada, quando disponível.
- [ ] Multiplicação multi-GPU validada, quando disponível.
- [ ] Utilização efetiva das GPUs comprovada.
- [ ] Validação numérica implementada.
- [ ] Instrumentação implementada.
- [ ] Resultados brutos preservados.
- [ ] CSV e JSON gerados.
- [ ] Consolidação automática funcional.
- [ ] Estatísticas calculadas.
- [ ] Gráficos gerados.
- [ ] Relatórios individuais gerados.
- [ ] Relatório consolidado gerado.
- [ ] README.md atualizado.
- [ ] HANDOFF.md atualizado.
- [ ] .gitignore atualizado.
- [ ] Testes automatizados executados.
- [ ] Procedimento de reprodução documentado.

Itens não aplicáveis por ausência de recursos deverão ser identificados e justificados, sem serem apresentados como concluídos.

# 24. ENTREGA FINAL

Ao concluir o projeto, apresentar:

1. Resumo executivo.
2. Arquitetura implementada.
3. Diagnóstico da infraestrutura.
4. Estrutura final do projeto.
5. Relação de arquivos criados e modificados.
6. Instruções de instalação.
7. Instruções de configuração.
8. Comandos Slurm.
9. Comandos Spark.
10. Comandos para execução CPU.
11. Comandos para execução GPU.
12. Comandos para consolidação.
13. Comandos para geração dos relatórios.
14. Resultados reais obtidos.
15. Comparação de desempenho.
16. Gráficos.
17. Limitações encontradas.
18. Pendências.
19. Procedimento de reprodução.
20. Estado atualizado do HANDOFF.md.

Apresente também:

```bash
git status
git diff --stat
git diff --check
```

Não execute commit ou push sem autorização.

# 25. INSTRUÇÃO INICIAL AO AGENTE

INICIE EXCLUSIVAMENTE PELA FASE 1 — DIAGNÓSTICO DA INFRAESTRUTURA.

Antes de escrever código:

1. Inspecione o workspace.
2. Identifique a infraestrutura HPC.
3. Levante os recursos disponíveis.
4. Identifique as versões dos softwares.
5. Avalie a integração Spark/Slurm.
6. Identifique as possibilidades de processamento CPU/GPU.
7. Registre limitações e dependências.
8. Gere o relatório de infraestrutura.
9. Apresente uma proposta de arquitetura compatível com o cluster.

Não comece instalando dependências.

Não altere configurações globais.

Não execute benchmarks pesados.

Não presuma que o ambiente é igual ao de outro cluster.

Aguarde a validação da arquitetura antes de iniciar as fases seguintes.

---

# RESULTADO ESPERADO

Entregar uma aplicação de benchmark de multiplicação de matrizes densas, baseada em Apache Spark e Slurm, adaptável a diferentes clusters HPC.

A aplicação deverá permitir avaliar e comparar o desempenho computacional em CPU, GPU e múltiplas GPUs, conforme os recursos existentes.

O projeto deverá possuir:

- Código modular.
- Configuração independente da infraestrutura.
- Execução reproduzível.
- Instrumentação confiável.
- Resultados rastreáveis.
- Consolidação automática.
- Relatórios técnicos individuais.
- Relatório consolidado profissional.
- Documentação completa.
- HANDOFF atualizado.
- Controle de versão organizado.

O resultado deverá ser tecnicamente defensável e suficientemente documentado para que outro pesquisador possa configurar, executar, reproduzir e validar os experimentos em outro ambiente HPC.
