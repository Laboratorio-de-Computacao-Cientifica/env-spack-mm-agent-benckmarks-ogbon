# Diretriz obrigatória: portabilidade entre clusters HPC

## 1. Princípio fundamental

Este projeto será executado em um cluster HPC cuja configuração é diferente de qualquer infraestrutura previamente utilizada.

Portanto, a implementação deverá ser completamente orientada à descoberta e adaptação da infraestrutura existente.

É expressamente proibido assumir previamente:

- Quantidade de nós computacionais.
- Nomes dos nós.
- Quantidade de CPUs.
- Quantidade de GPUs.
- Modelos de processadores e aceleradores.
- Quantidade de memória RAM.
- Partições do Slurm.
- Configurações do escalonador.
- Sistema operacional.
- Versões do Java, Python, Spark e CUDA.
- Existência de Spack, Environment Modules ou Conda.
- Caminhos de instalação.
- Topologia de rede.
- Disponibilidade de armazenamento compartilhado.
- Modalidade de execução do Spark.

Todas essas informações deverão ser descobertas no próprio ambiente.

## 2. Fase obrigatória de reconhecimento

Antes de implementar a aplicação, realize um levantamento da infraestrutura.

Identifique:

1. Nó de acesso e nós computacionais.
2. Partições disponíveis.
3. Características de cada nó.
4. CPUs e memória disponíveis.
5. GPUs e memória de cada dispositivo.
6. Recursos de interconexão, quando identificáveis.
7. Versões dos softwares disponíveis.
8. Gerenciadores de ambientes e dependências.
9. Configuração do Slurm.
10. Restrições de execução e políticas de alocação.

Utilize comandos compatíveis com o ambiente encontrado.

Não execute experimentos computacionalmente pesados durante essa fase.

## 3. Arquitetura adaptativa

A aplicação deverá possuir uma camada de descoberta de infraestrutura e outra de configuração experimental.

A configuração deverá ser construída a partir dos recursos efetivamente identificados.

Não utilize nomes fixos de nós ou partições diretamente no código-fonte.

Armazene as informações descobertas em:

- config/hardware.yaml
- config/slurm.yaml
- config/spark.yaml
- config/benchmark.yaml

Quando necessário, disponibilize arquivos de configuração específicos para cada cluster, sem alterar o núcleo da aplicação.

## 4. Perfis experimentais dinâmicos

A aplicação deverá identificar quais configurações são possíveis.

Perfis obrigatórios:

- CPU: execução sem utilização de GPU.
- GPU-1: execução com uma GPU, quando disponível.
- GPU-N: execução com múltiplas GPUs, quando disponíveis e suportadas.

A quantidade de GPUs deverá ser parametrizável.

Caso o cluster não disponibilize GPUs, o projeto deverá continuar funcional no perfil CPU, documentando os experimentos não executáveis.

Não simule resultados de configurações indisponíveis.

## 5. Compatibilidade Spark e Slurm

A arquitetura de integração deverá ser escolhida após o diagnóstico.

Avalie as modalidades tecnicamente compatíveis com o cluster.

A configuração deverá respeitar:

- Recursos concedidos pelo Slurm.
- Limites de memória.
- Quantidade de CPUs.
- Recursos GPU.
- Política de comunicação entre nós.
- Disponibilidade de armazenamento compartilhado.
- Regras de inicialização e finalização de serviços.

Não instale ou altere componentes globais sem autorização.

## 6. Reprodutibilidade e rastreabilidade

Cada execução deverá registrar:

- Identificação do cluster.
- Identificação do nó ou nós utilizados.
- Configuração de hardware.
- Versões dos softwares.
- Configuração do Spark.
- Recursos concedidos pelo Slurm.
- Identificação do job.
- Parâmetros experimentais.
- Métricas coletadas.
- Resultados.
- Data e hora.

O relatório consolidado deverá identificar claramente a infraestrutura de cada execução.

Resultados obtidos em clusters diferentes não deverão ser misturados sem identificação e análise das diferenças de hardware e software.

## 7. Portabilidade do projeto

A aplicação deverá separar as regras de negócio das configurações específicas do cluster.

A alteração de infraestrutura deverá exigir, preferencialmente, apenas:

- Novo diagnóstico.
- Atualização dos arquivos YAML.
- Ajuste dos scripts de submissão, quando necessário.

Não deverá exigir reescrita do núcleo matemático, dos módulos estatísticos ou dos geradores de relatórios.

## 8. Critério de aceitação

O projeto somente será considerado portável quando puder ser configurado em uma infraestrutura HPC diferente por meio da descoberta de recursos e adaptação de configurações, sem dependência de nomes, caminhos ou características específicas do cluster de desenvolvimento original.