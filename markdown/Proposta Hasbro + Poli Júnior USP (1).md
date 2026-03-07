<!-- image -->

## Programa de Automação Operacional e Cockpit Diário Logístico-Comercial | Hasbro

Proposta de Parceria: Desenvolvimento de um sistema de automação intermediário responsável por tratar, consolidar e atualizar automaticamente as bases de Customer Service, Faturamento e Tracking Logístico, integrando-as aos dashboards existentes e automatizando o envio diário consolidado.

<!-- image -->

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente, a Hasbro realiza processos críticos de consolidação de dados operacionais por meio de extrações  manuais  do  SAP  e  do  TMS,  com  posterior  tratamento  em  Excel.  As  bases  são manipuladas diariamente para  gerar  análises  de  carteira  de pedidos , faturamento e status logístico  (agendamento  e  entrega),  que  alimentam  diferentes  dashboards  utilizados  pelo  time comercial e operacional.

Esses  processos  envolvem  múltiplas pessoas e  demandam  entre  2  e  3 horas  diárias por colaborador, incluindo limpeza de dados, aplicação de regras condicionais (IFs), concatenação de planilhas e atualização manual dos BI's. Apesar de os dashboards já existirem (em grande parte estruturados),  a  geração  da  base  tratada  que  os  alimenta  ainda  depende  de  esforço manual recorrente.

<!-- image -->

<!-- image -->

oun!

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

O modelo atual gera ineficiência operacional e risco estrutural para um processo que é diário, crítico e sazonalmente mais complexo (especialmente em períodos de pico como setembro e outubro).

## Principais problemas:

- Dependência excessiva de manipulação manual em Excel
- Alto consumo de horas operacionais com baixo valor estratégico
- Risco de erros em regras condicionais e consolidações

## Por que é relevante atuar agora:

- Processo é diário → o ganho acumulado anual é significativo
- O volume aumenta em períodos sazonais → risco operacional cresce
- A informação impacta diretamente decisões comerciais e logísticas

<!-- image -->

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

Propõe-se  a  criação  de  um  motor  único  de automação operacional,  atuando  externamente  ao  SAP  (sem necessidade de integração direta neste momento), responsável por centralizar , tratar e consolidar todas as bases extraídas manualmente.

A solução será estruturada para receber os dados de Customer Service, Faturamento e Tracking Logístico (TMS + Transportadora), aplicar automaticamente as regras condicionais, realizar concatenações por chave (ex: nota fiscal), padronizar status e atualizar os dashboards existentes.

## Retorno Esperado:

- Redução expressiva de horas operacionais recorrentes
- Aumento de confiabilidade dos dados
- Melhoria na velocidade de tomada de decisão comercial

<!-- image -->

<!-- image -->

## O Caso de Negócio

## Benefícios:

- Redução direta de custo operacional (~R$ 119 mil/ano)
- Mitigação de risco de erro manual em processo crítico diário
- Aumento da capacidade analítica do time comercial e logístico

## Considerações:

- 3 colaboradores envolvidos diretamente
- Média de 2,5 horas/dia por colaborador
- 22 dias úteis/mês
- Custo médio estimado por hora: R$ 50
- Tracking adicional: 1,5h/dia

## Cálculo de Horas:

## Customer Service + Faturamento:

- 3 pessoas × 2,5h × 22 dias = 165 horas/mês
- 165h × R$ 50 = R$ 8.250/mês
- Impacto anual: R$ 8.250 × 12 = R$ 99.000

## Impacto Financeiro Total Estimado

- 99.000 (Customer Service + Faturamento) + 19.800 (Tracking Logístico) =

## R$ 118.800 de economia por ano em horas operacionais diretas

<!-- image -->

## Tracking Logístico:

- 1,5h × 22 dias = 33 horas/mês
- 33h × R$ 50 = R$ 1.650/mês
- Impacto anual: R$ 19.800

<!-- image -->

<!-- image -->

## Agenda

## Módulos e Entregas Módulos e Entregas

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

<!-- image -->

## Módulos

## Customer Service Customer Service

Tracking Logístico

<!-- image -->

<!-- image -->

## Etapas do Módulo 1 - Customer Service

<!-- image -->

Imersão no Contexto (1) ETAPA 1

Scripts de Tratamento ETAPA 2

<!-- image -->

Automático (2)

Criação da Interface de Input e ETAPA 3

<!-- image -->

Conexão com a Dashboard (1)

<!-- image -->

<!-- image -->

<!-- image -->

Validação e Documentação Final (1/2) ETAPA 4

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir compreensão profunda da lógica operacional antes da automação, evitando replicar ineficiências e assegurando aderência total à realidade do time.

## Principais Atividades:

- Levantamento detalhado da estrutura da base do SAP (colunas, tipos de dados, chaves)
- Liberação dos acessos aos dados extraídos do sistema SAP
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Alinhamento de expectativas e definição dos indicadores e visões desejadas.
- Entregável de Valor: Entendimento técnico e funcional do processo, definindo requisitos e lógica operacional para guiar a automação e a construção da interface.

## Etapa 2 - Scripts de Tratamento Automático

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Eliminar o trabalho manual repetitivo e garantir consistência no processamento dos dados.

## Principais Atividades:

- Desenvolvimento do motor de ingestão da base bruta extraída do SAP.
- Implementação automatizada das regras condicionais mapeadas.
- Testes de execução e validação de resultados intermediários com a equipe.

Pipeline automatizado que executa o processamento de dados diários de forma

- Entregável de Valor: padronizada, rápida e livre de intervenção manual.

## Etapa 3 - Criação da Interface de Input e Conexão com a Dashboard

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Criar experiência operacional simples, segura e sustentável, mantendo o processo externo ao SAP conforme premissa do projeto.

## Principais Atividades:

- Desenvolvimento de interface simples para upload da base extraída do SAP.
- Integração com a base automatizada e atualização automática dos dados .
- Conexão da base tratada ao BI já existente.

Painel interativo que centraliza dados de maneira automatizada, além de

- Entregável de Valor: conexão com dashboard atual.

## Etapa 4 - Validação e Documentação Final

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1/2 Semana

Objetivo Estratégico: Assegurar precisão do processo automatizado e garantir autonomia futura da equipe no uso e manutenção da solução.

## Principais Atividades:

- Validação conjunta de resultados e ajustes finais .
- Documentação técnica e funcional da automação e do painel.
- Transferência de conhecimento e orientação de uso .
- Entregável de Valor: Solução validada, documentada e operável pela equipe, com clareza sobre funcionamento, uso e manutenção.

## Entregas Principais do Módulo 1 - Customer Service

<!-- image -->

<!-- image -->

## Motor de Tratamento e Padronização da Base de CS

Desenvolvimento de rotina automatizada para ingestão da base extraída  do  SAP, aplicação de regras de negócio (IFs condicionais já mapeados), limpeza de dados, padronização  de  colunas  relevantes  (5-8  principais),  consolidação  com  base  de faturamento e geração de base final estruturada para consumo analítico. A solução contemplará parametrização para suportar variações sazonais de volume.

## Consolidação Automatizada CS + Faturamento

Implementação  de  lógica  de  consolidação  entre  carteira  de  pedidos  e  base  de faturamento  (extraída  do  SAP),  garantindo  cruzamento  estruturado  e  atualização automática da base que alimenta o BI já existente. Inclui validação de integridade de chaves e eliminação de manipulações manuais em Excel.

<!-- image -->

<!-- image -->

## Equipe Dedicada ao Módulo 1 - Customer Service

## 1 Consultor de Dados por 4,5 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Hasbro:

- Serão realizados reports semanais de pelo menos 30 minutos entre os stakeholders e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

<!-- image -->

## Módulos

Customer Service

## Tracking Logístico Tracking Logístico

<!-- image -->

<!-- image -->

## Etapas do Módulo 2 - Tracking Logístico

<!-- image -->

Imersão no Contexto (1) ETAPA 1

ETAPA 2

<!-- image -->

Concatenação e Tratamento das Bases (1)

<!-- image -->

Ajustes na Dashboard e Interface de Input (2) ETAPA 3

<!-- image -->

<!-- image -->

<!-- image -->

Validação e Documentação Final (1/2) ETAPA 4

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Compreender o fluxo operacional atual, regras de tratamento dos dados e critérios utilizados no processo manual, garantindo precisão no desenho da automação.

## Principais Atividades:

- Levantamento detalhado das rotinas, regras e dependências do processo atual.
- Liberação dos acessos aos dados extraídos do sistema TMS e DHL
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Alinhamento de expectativas e definição dos indicadores e visões desejadas.
- Entregável de Valor: Entendimento técnico e funcional do processo, definindo requisitos e lógica operacional para guiar a automação e a construção da interface.

## Etapa 2 - Concatenação e Tratamento das Bases

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Eliminar a manipulação manual de consolidação e classificação, reduzindo risco de inconsistência e garantindo atualização escalável.

## Principais Atividades:

- Desenvolvimento do motor automatizado de concatenação entre base TMS e base DHL via chave (Nota Fiscal).
- Implementação das regras condicionais para classificação automática de status logístico.
- Geração da base consolidada estruturada para consumo analítico.
- Entregável de Valor: Rotina de concatenação funcional e tratamento para ingestão do BI.

## Etapa 3 - Ajustes na Dashboard e Interface de Input

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Garantir fluidez operacional e confiabilidade no processo, transformando o BI atual em um painel totalmente alimentado por base automatizada.

## Principais Atividades:

- Adequação do dashboard existente à nova base consolidada.
- Implementação de possíveis melhorias incrementais (novos filtros, refinamento de status, padronização visual).
- Desenvolvimento de interface simples para upload das duas bases (TMS + DHL).
- Entregável de Valor: Dashboard conectado à base automatizada e Interface funcional de input com validações básicas implementadas.

## Etapa 4 - Validação e Documentação Final

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1/2 Semana

Objetivo Estratégico: Assegurar precisão do processo automatizado e garantir autonomia futura da equipe no uso e manutenção da solução.

## Principais Atividades:

- Validação conjunta de resultados e ajustes finais .
- Documentação técnica e funcional da automação e do painel.
- Transferência de conhecimento e orientação de uso .
- Entregável de Valor: Solução validada, documentada e operável pela equipe, com clareza sobre funcionamento, uso e manutenção.

## Entregas Principais do Módulo 2 - Tracking Logístico

<!-- image -->

<!-- image -->

## Motor de Concatenação TMS + Transportadora

Desenvolvimento de rotina automatizada para cruzamento das bases do TMS e da DHL por chave (Nota Fiscal), com aplicação de regras condicionais para classificação automática  de  status  logístico:  Carga  Agendada;  Em  Processo  de  Agendamento; Carga  Entregue.  A  rotina  incluirá  limpeza  de  colunas  irrelevantes,  padronização  e geração de base consolidada pronta para BI.

## Base Estruturada para BI de Tracking

Geração automática da base final que alimenta o dashboard já existente (80-90% estruturado),  com  possibilidade  de  ajustes  incrementais  (novos  filtros,  pequenas melhorias  estruturais).  A  base  será  padronizada  para  atualização  recorrente  sem necessidade de manipulação manual.

<!-- image -->

<!-- image -->

## Equipe Dedicada ao Módulo 2 - Tracking Logístico

## 1 Consultor de Dados por 4,5 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Hasbro:

- Serão realizados reports semanais de pelo menos 30 minutos entre os stakeholders e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

<!-- image -->

## Agenda

Módulos e Entregas Módulos e Entregas

## Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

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

A Klabin, maior produtora de celulose do Brasil, enfrentava um gargalo estratégico que gerava grande frustração interna: seu processo de análise decisória era sobrecarregado por esforço manual e retrabalho recorrente. A equipe dedicava 10 horas semanais a extrair e tratar dados, um tempo valioso que era desviado de atividades estratégicas, criando um sentimento de estagnação e retardando a capacidade de resposta da empresa em um mercado dinâmico.

## Solução

Em parceria com a Klabin, foi desenvolvida uma nova capacidade de inteligência de negócios. Um script robusto em Python foi criado para automatizar 100% da captação, limpeza e transformação das bases de dados. Adicionalmente, três dashboards interativos no Power BI foram implementados, conectados diretamente ao script para fornecer atualizações contínuas e visualizações geográficas da área de atuação da empresa.

<!-- image -->

## Impacto &amp; ROI

A automação transformou o fluxo de trabalho, gerando um ambiente mais fluido e produtivo.

- Redução de 450 horas anuais de trabalho  manual,  redirecionando a equipe para atividades de maior valor estratégico.
- Aumento da agilidade e precisão na tomada de decisões, impulsionadas por dados atualizados e acessíveis em tempo real.

## Case de Sucesso

<!-- image -->

## Situação

Em fase de expansão de franquias, a Chilli Beans gerenciava dados de múltiplas plataformas de CRM de forma manual, utilizando o Excel.

## Complicação

O processo manual era intensivo em trabalho, gerava retrabalho e retardava a obtenção de insights, dificultando a tomada de decisões ágeis e assertivas, cruciais para a expansão.

<!-- image -->

## Resolução

Foram criados dashboards consolidados no Power BI, unificando as fontes de dados (CRM, redes sociais). A automação fortaleceu a cultura Data Driven e reduziu custos operacionais, aumentando a capacidade estratégica para impulsionar o crescimento da rede.

## Cases de Sucesso

<!-- image -->

## Problema

A área de Negócios da Centauro enfrentava uma barreira cultural: a dificuldade em consolidar uma cultura Data-Driven. Decisões estratégicas cruciais, como a identificação de Best Sellers, eram tomadas com base na intuição, não em dados, gerando insegurança na equipe e limitando o potencial de crescimento da empresa.

## Solução

Para catalisar a transformação cultural, foi desenvolvida uma solução de ponta a ponta. Um script em Python foi criado para realizar análises cruciais, incluindo uma metodologia para identificação de Best Sellers, análise de paridade de produtos e share de devolução por marca. Esses insights foram disponibilizados através de dashboards interativos em Power BI, democratizando o acesso aos dados para toda a equipe de Negócios.

<!-- image -->

## Impacto &amp; ROI

A solução foi fundamental para implementar uma cultura DataDriven  na  Centauro,  com  decisões baseadas em dados históricos.

- Aumento do potencial de vendas através de um conhecimento aprofundado sobre o comportamento  do  cliente  e  a performance dos produtos.
- Decisões mais eficazes para a alocação de recursos, campanhas de marketing e gestão de portfólio.

<!-- image -->

## Agenda

Módulos e Entregas Módulos e Entregas

Porque a Poli Júnior? Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

<!-- image -->

## Condições Comerciais

<!-- image -->

<!-- image -->

1. No decorrer do projeto, serão realizadas reuniões entre a equipe da Poli Júnior e o cliente para coleta de dados, discussão do andamento do projeto e apresentação de resultados - o cliente se compromete em ter disponibilidade para tais encontros e troca de informações;
2. As atividades têm início e fim a partir das datas que serão estabelecidas no contrato, documento elaborado mediante a aprovação desta proposta por ambas as partes, Poli Júnior e cliente; 2.
3. As informações contidas nesta proposta são confidenciais, não devendo ser utilizadas ou apresentadas por qualquer outra pessoa sem o consentimento de ambas as partes; 3.
4. A equipe da Poli Júnior não trabalhará durante as semanas de prova da Escola Politécnica; 4.
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 20/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

## Condições Comerciais - Módulo 1: Customer Service

<!-- image -->

Duração

## 4,5 Semanas

1 Analista e 1 Validador

## Impacto

Redução estrutural do esforço manual diário na consolidação de carteira e faturamento, aumentando confiabilidade e velocidade da informação comercial.

<!-- image -->

<!-- image -->

Investimento

2x R$4.500,00

Total: R$9.000

## Condições Comerciais - Módulo 2: Tracking Logístico

<!-- image -->

Duração

## 4,5 Semanas

1 Analista e 1 Validador

## Impacto

Padronização e automação da visibilidade de status logístico por nota fiscal, reduzindo retrabalho e risco de inconsistência operacional.

<!-- image -->

<!-- image -->

Investimento

2x R$4.500,00

Total: R$9.000

## Condições Comerciais - Completo

<!-- image -->

Duração

4,5 Semanas

2 Analistas e 1 Validador

## Impacto

Transformação de um processo operacional manual e fragmentado em um fluxo automatizado, confiável e escalável de inteligência operacional diária.

<!-- image -->

<!-- image -->

Investimento

3x R$6.000,00

Total: R$18.000

Condição: Aprovação verbal até 27/02/2025 e assinatura do contrato até 13/03/2025

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

Coordenador de Negócios

Lucas Moreno

lucas.moreno@polijunior.com.br

(11) 94331-2006

Coordenador de Projetos

Arthur Okada

arthur.okada@polijunior.com.br

(11) 98058-5051

Representante de Vendas

Paulo Pastorelli

paulo.pastorelli@polijunior.com.br

(11) 95318-0679

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->