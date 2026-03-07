<!-- image -->

## Plataforma corporativa para gestão de projetos

Proposta de Parceria: Desenvolvimento de uma solução escalável para planejamento e operação, sustentada por um Data Lake que garante integridade, histórico e análises confiáveis.

<!-- image -->

Dados &amp; IA por Poli Júnior

14 de janeiro, 2025

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente, a Aeris não possui uma plataforma corporativa centralizada para  apoiar  a  gestão  de  projetos  e recursos da operação, incluindo o registro estruturado de apontamentos, alocação de equipes e acompanhamento do andamento das atividades. As informações necessárias para gerir o dia a dia ainda não estão  consolidadas  em  um  sistema  único,  e  o  processo  depende  de controles  distribuídos entre  diferentes rotinas e ferramentas.

Nesse contexto, há a necessidade de desenvolver uma solução dedicada que padronize o registro e a consulta dos dados operacionais, garantindo uma base única para sustentar a operação e servir de apoio à tomada de decisão.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Sem  uma  plataforma  corporativa  única,  a  gestão  de  projetos  e  recursos  da  operação  fica dependente de controles distribuídos e consolidações manuais, o que reduz a visibilidade do andamento das frentes e dificulta decisões rápidas no dia a dia. Em um contexto com execução em campo, essa falta de centralização torna mais difícil acompanhar status de projetos, alocação de equipes e disponibilidade de pessoas para reposição, além de limitar a padronização do registro de informações .

Além disso,  o  controle  de  'planejado  versus  realizado'  -  especialmente  em  horas  -  exige  acompanhamento contínuo e detalhado, já que os projetos são vendidos com premissas e limites de esforço. Sem apontamentos estruturados por atividade e período, fica mais difícil identificar desvios a tempo e atuar preventivamente.

## Porque isso é relevante:

- Risco de desvio de custo e esforço: sem controle contínuo, aumenta a chance de ultrapassar o orçamento de horas, perder margem e identificar o desvio apenas quando já está avançado;
- Risco de atrasos e gestão reativa: com baixa visibilidade, reposições e ajustes tendem a acontecer em cima da hora, elevando retrabalho e impactando prazos.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A proposta da Poli Júnior é desenvolver uma plataforma corporativa única para gestão de projetos e recursos, centralizando  os  registros  operacionais  em  um  sistema  aderente  à  rotina  do  time.  A  solução  permitirá acompanhar, em um só lugar , projetos, equipes, técnicos, apontamentos e evolução das atividades, garantindo padronização dos inputs e consistência das informações.

Para  sustentar  essa  operação  com robustez e escalabilidade ,  a  plataforma  será  apoiada  por  um  Data  Lake estruturado,  responsável  por armazenar e organizar todos  os  dados  gerados  na  operação  (apontamentos, status,  histórico,  treinamentos  e  alocações).  Com  isso,  os  dados  passam  a  ter  uma base  única e rastreável , pronta para relatórios e análises

## O que a Aeris poderá fazer com essa solução:

- Acompanhar a operação em tempo real: visualizar status dos projetos, andamento por etapa, horas planejadas vs. realizadas, produtividade e apontamentos por atividade/técnico
- Planejar  e  alocar  recursos  com  previsibilidade:  gerir  equipes  e  disponibilidade,  antecipar  necessidades  de reposição e organizar ciclos de trabalho

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Nossa Abordagem

<!-- image -->

<!-- image -->

## Nossa Abordagem

<!-- image -->

<!-- image -->

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Centralizar a gestão operacional em uma plataforma corporativa

Estruturar  um  sistema  único  para  registrar  e  acompanhar  projetos,  equipes,  técnicos  e apontamentos, garantindo padronização do processo e visibilidade consolidada para operação e planejamento.

## Garantir robustez e escalabilidade com uma base de dados estruturada

Implementar um Data Lake para armazenar e organizar os dados gerados pela plataforma com rastreabilidade e segurança, viabilizando relatórios confiáveis e sustentando o crescimento de volume e usuários ao longo do tempo.

## Fase 1 - Imersão no contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo de como os processos da Aeris funcionam hoje de ponta a ponta.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Aeris;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados ;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Criar Ambiente em Cloud

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Disponibilizar uma infraestrutura escalável, segura e bem organizada para ingestão e armazenamento dos dados corporativos da Aeris.

## Principais Atividades:

- Criação da infraestrutura do datalake, garantindo escalabilidade, segurança e alta disponibilidade.
- Definição do storage do Data Lake (estrutura de pastas/buckets);
- Criação das camadas de dados raw/bronze → silver → gold;
- Implementação dos pipelines de ingestão e transformação (ETL/ELT) entre a plataforma e o Data Lake;
- Entregável de Valor: Estruturação do ambiente responsável por armazenar, organizar e disponibilizar todos os dados gerados pela plataforma.

## Fase 3 - Desenvolvimento da interface

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Construir uma interface corporativa, didática e orientada ao uso para gerenciamento do andamento e desempenho dos projetos da Aeris

## Principais Atividades:

- Aplicação interativa em Streamlit , integrada à camada de dados;
- Implementação do cadastro e gestão de projetos (cliente, responsáveis, status e etapas), com visão de andamento e histórico;
- Criação das telas de montagem de equipes e alocação de técnicos por projeto, incluindo visão de disponibilidade (ativo, bench/stand-by) para facilitar reposições e planejamento;
- Construção das visões de indicadores (status, etapas, horas, produtividade, planejado vs. realizado);
- Entregável de Valor: Interface contendo os módulos de gestão de projetos, equipes e alocação, apontamentos por atividade e gestão de técnicos.

## Fase 4 - Definição do output e exportação

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Disponibilizar os dados gerados na plataforma em formatos operacionais reutilizáveis.

## Principais Atividades:

- Desenvolver botões/rotas de exportação na plataforma para gerar CSV's;
- Entender as regras de consolidação e como os dados serão agrupados ;
- Validação prática com os usuários;
- Entregável de Valor: Conjunto de exports estruturados prontos para uso em validações, cruzamentos e processos internos.

## Fase 5 - Validação e Documentação Final

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras do sistema.

## Principais Atividades:

- Validação com a equipe da Aeris sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da Aeris;
- Apresentação final do projeto
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 9 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Aeris:

- Serão realizados reports semanais de pelo menos 30 minutos entre os stakeholders e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

## Porque a Poli Júnior? Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Quem Somos?

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

A Poli Júnior é uma instituição constituída por alunos de Graduação da Escola Politécnica de Engenharia da USP.

Localizados  na melhor  faculdade  de  engenharia  da  América  Latina ,  seu  projeto  é impulsionado  pelo  mais  alto  rigor  e  talentos  de  engenharia  da  Escola  Politécnica, garantindo acesso ao que há de mais inovador em tecnologias, resultando em soluções criativas, ágeis e livres dos vícios de mercado tradicionais.

Nossa  excelência  e  agilidade  é  refinada  por  treinamentos  e  parcerias  com  as  maiores consultorias  do  mundo,  como  McKinsey,  BCG  e  Bain  &amp;  Company  -  visando  aplicar  o mesmo padrão de excelência e pensamento estratégico em todos os projetos.

## Nossos Parceiros

<!-- image -->

<!-- image -->

## Quem Confia em Nossas Soluções:

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Nossa História

<!-- image -->

+35 2000 +

Anos de História

Projetos Concluídos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

das Américas

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

A Ultragaz operava com uma visibilidade limitada sobre sua operação de fabricação de botijões, gerando um ambiente de incerteza para os gestores. A falta de métricas consolidadas sobre controle de qualidade e eficiência prejudicava a tomada de decisões, ocultando problemas operacionais e oportunidades de melhoria que poderiam impactar a segurança e a rentabilidade, deixando a liderança sem as ferramentas necessárias para agir com confiança.

## Solução

Foi construída uma nova capacidade de monitoramento estratégico. O projeto começou com um profundo entendimento das métricas desejadas pela empresa, resultando na estruturação de cinco novos indicadores-chave em ETL. Em seguida, foram criadas queries SQL no Azure Databricks para consolidar dados históricos e a orquestração foi implementada via Azure Data Factory, garantindo um fluxo de dados robusto e automatizado.

<!-- image -->

## Impacto &amp; ROI

Os novos indicadores proporcionaram  um  direcionamento mais assertivo e uma base sólida para a otimização contínua.

- Maior potencial de eficiência pela identificação  e  resolução  rápida de falhas nas linhas de produção.
- Criação de uma  base  analítica com  visões macro  e históricas para  a  otimização  contínua  dos processos de fabricação.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

A Klabin, maior produtora de celulose do Brasil, enfrentava um gargalo estratégico que gerava grande frustração interna: seu processo de análise decisória era sobrecarregado por esforço manual e retrabalho recorrente. A equipe dedicava 10 horas semanais a extrair e tratar dados, um tempo valioso que era desviado de atividades estratégicas, criando um sentimento de estagnação e retardando a capacidade de resposta da empresa em um mercado dinâmico.

## Solução

Em parceria com a Klabin, foi desenvolvida uma nova capacidade de inteligência de negócios. Um script robusto em Python foi criado para automatizar 100% da captação, limpeza e transformação das bases de dados. Adicionalmente, uma interface interativa no Streamlift foi implementada, conectada diretamente ao script para fornecer atualizações contínuas e visualizações geográficas da área de atuação da empresa.

<!-- image -->

## Impacto &amp; ROI

A automação transformou o fluxo de trabalho, gerando um ambiente mais fluido e produtivo.

- Redução de 450 horas anuais de trabalho  manual,  redirecionando a equipe para atividades de maior valor estratégico.
- Aumento da agilidade e precisão na tomada de decisões, impulsionadas por dados atualizados e acessíveis em tempo real.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

## Condições Comerciais Condições Comerciais

<!-- image -->

## Condições Comerciais

1. No decorrer do projeto, serão realizadas reuniões entre a equipe da Poli Júnior e o cliente para coleta de dados, discussão do andamento do projeto e apresentação de resultados - o cliente se compromete em ter disponibilidade para tais encontros e troca de informações;
2. As atividades têm início e fim a partir das datas que serão estabelecidas no contrato, documento elaborado mediante a aprovação desta proposta por ambas as partes, Poli Júnior e cliente; 2.
3. As informações contidas nesta proposta são confidenciais, não devendo ser utilizadas ou apresentadas por qualquer outra pessoa sem o consentimento de ambas as partes; 3.
4. A equipe da Poli Júnior não trabalhará durante as semanas de prova da Escola Politécnica; 4.
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 14/01/2025; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Alinhamentos

<!-- image -->

## Precificação Cloud:

Azure Data Lake Storage Gen2: ~US$ 0,018 por GB-mês

Google Cloud em Cloud Storage: ~US$ 0,02 por GB-mês

AWS em Amazon S3: ~US$ 0,023 por GB-mês

<!-- image -->

## Alinhamentos

<!-- image -->

## Por que uma plataforma gerada por IA não é o ideal para uso corporativo

Embora ferramentas de IA possam ajudar a prototipar rapidamente telas e fluxos e deixar a solução 'organizada' em  um  primeiro  momento,  elas  normalmente  não  são  o  caminho  ideal  para  construir  uma  plataforma corporativa que precisa sustentar a operação no dia a dia. Em geral, esses setups acabam tendo limitações para controle  fino  de  regras  de  negócio,  validações  críticas  e,  principalmente,  para  evoluir  o  sistema  de  forma previsível conforme surgem novos cenários e necessidades.

Além disso, quando o objetivo é ter um sistema que vire base oficial da empresa, entram requisitos que vão além de  funcionar:  governança  e  gestão  de  dados  (padronização,  integridade,  rastreabilidade/histórico,  controle  de acesso, auditoria e qualidade), além de escalabilidade e manutenção (performance com aumento de usuários e volume, versionamento, testes e estabilidade). Nossa solução prioriza exatamente isso: construir uma plataforma com  arquitetura  bem  definida  e  camada  de  dados  robusta  (Data  Lake),  garantindo  que  o  sistema  seja sustentável, seguro e escalável - e que os dados gerados possam ser confiáveis para operação, gestão e futuras integrações.

<!-- image -->

## Condições Comerciais - Plataforma de gestão de projetos

<!-- image -->

Duração 9 semanas 2 consultores

<!-- image -->

Investimento

5x R$7.600,00 Total: R$38.000

## Entregas Principais

- Plataforma corporativa de gestão operacional
- Documentação para futuras manutenções

Condição: Aprovação verbal até 04/02/2026 e assinatura do contrato até 14/02/2026

## Condições Comerciais - Plataforma de gestão de projetos

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

5x R$8.900,00

Total: R$44.500

## Entregas Principais

- Plataforma corporativa de gestão operacional
- Documentação para futuras manutenções

Condição: Aprovação verbal até 04/02/2026 e assinatura do contrato até 14/02/2026

## Condições Comerciais - Plataforma de gestão de projetos e ferramentas

<!-- image -->

<!-- image -->

## Entregas Principais

- Plataforma corporativa  de  gestão operacional de projetos e ferramentas
- Documentação para futuras manutenções

<!-- image -->

Investimento

5x R$8.600,00

Total: R$43.000

Condição: Aprovação verbal até 04/02/2026 e assinatura do contrato até 14/02/2026

## Condições Comerciais - Plataforma de gestão de projetos e ferramentas

<!-- image -->

Duração

9 semanas

3 consultores

## Entregas Principais

- Plataforma corporativa  de  gestão operacional de projetos e ferramentas
- Documentação para futuras manutenções

<!-- image -->

Investimento

6x R$9.583,33

Total: R$57.500

Condição: Aprovação verbal até 04/02/2026 e assinatura do contrato até 14/02/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

(11) 99128 - 5784

Matheus Haug

matheus.haug@polijunior.com.br

(34) 99811 - 4873

Fernanda Guarato

fernanda.guarato@polijunior.com.br

<!-- image -->

<!-- image -->

<!-- image -->