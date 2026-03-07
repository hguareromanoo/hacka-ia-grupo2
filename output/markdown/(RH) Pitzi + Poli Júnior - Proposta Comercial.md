<!-- image -->

## Integração de Dados e Painel de Indicadores de RH

Proposta de Parceria: Conexão das fontes do RH e padronização das informações para alimentar um dashboard com KPIs principais e secundários, sem esforço manual recorrente.

<!-- image -->

itzi

Dados &amp; IA por Poli Júnior

20 de fevereiro, 2026

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A  área  de  RH  da  Pitzi  hoje  depende  de  um  processo  pouco  automatizado  para  consolidar  informações  de pessoas e atualizar indicadores, o que exige replicar a mesma informação em múltiplas bases e planilhas com finalidades diferentes (indicadores internos, reportes para TI, folha, controladoria, etc). No fechamento de cada mês,  esse  fluxo  gera  retrabalho  recorrente,  aumenta  o  risco  de  inconsistências  e  reduz  a  confiabilidade  dos dados, fazendo com que o time frequentemente precise checar números em várias fontes antes de confiar em qualquer informação.

Ao mesmo tempo, a Pitzi está em um momento importante de transição e reorganização do ecossistema de sistemas do RH. Esse movimento abre uma oportunidade clara para estruturar uma base mais consistente e um fluxo  simples  de  atualização  que  sustente  o  acompanhamento  de  KPIs  (como  headcount,  turnover  e contratação) de forma contínua, sem voltar ao esforço manual que hoje torna o processo pouco sustentável.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje o RH da Pitzi enfrenta um cenário em que quase nada é automatizado e a atualização das informações depende de esforço manual recorrente, com dados espalhados em bases diferentes (sistemas e planilhas) que não  se  conversam  e  não  são  totalmente  confiáveis,  exigindo  replicação  constante  da  mesma  informação  em vários lugares e checagens cruzadas para validar números. Com isso, o acompanhamento de indicadores não se sustenta de forma contínua, o monitoramento não é em tempo real, parte dos dados depende de imputação manual e, mesmo com a migração para DP e Hero, ainda permanecem controles paralelos e 'rodas por fora', o que mantém o retrabalho e o risco de inconsistências.

## Porque isso é relevante:

- Gestão vira reativa e sem confiança: sem monitoramento consistente, o RH tende a perceber problemas tarde como aumento de turnover em uma área ou variação de headcount por diretoria;
- Risco  operacional  e  custo  invisível  de  tempo:  dados  duplicados  em  várias  bases  elevam  a  chance  de  erro  em informações sensíveis, além de consumir capacidade do time com tarefas repetitivas.

<!-- image -->

Fpitzi

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propõe estruturar um fluxo sustentável de dados de RH, conectando as principais fontes (DP para CLT,  Hero  para  PJ  e  eventuais  planilhas  necessárias)  para  consolidar  as  informações  em  uma  base  confiável  e automatizar  a atualização  dos  indicadores,  reduzindo  drasticamente  a  replicação  manual  e  garantindo consistência entre cadastros, movimentações e métricas. A partir dessa integração, implementamos um BI com uma visão executiva de KPIs principais e uma visão complementar de sub-KPIs, com atualização recorrente (ex.: mensal) e regras claras de cálculo,  permitindo  que  o  time  passe  a  acompanhar  headcount,  turnover,  custos  e dinâmicas de contratação com rastreabilidade e sem depender de 'copiar e colar'.

## O que a Pitzi poderia fazer com essa solução:

- Gestão proativa de pessoas: monitorar indicadores e identificar rapidamente onde estão os gargalos do RH;
- Eficiência operacional e governança: reduzir retrabalho e risco de inconsistência em dados sensíveis (folha, férias, absenteísmo  e  controles  de  PJ),  aumentando  a  confiança  nos  números  e  liberando  o  time  para  atuar  mais estrategicamente.

<!-- image -->

<!-- image -->

Fpitzi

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

## Fase 1 - Entendimento do negócio e contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo do processo atual e das necessidades do time de RH da Pitzi.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Pitzi;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados , ao DP e ao Hero;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Extração e conexão dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Estabelecer um fluxo confiável de captura dos dados internos de RH, conectando as fontes para formar a base que sustentará os indicadores, eliminando dependência de coletas manuais.

## Principais Atividades:

- Levantamento técnico das fontes e acessos (DP, Hero e demais planilhas existentes);
- Mapeamento dos campos essenciais e chaves de integração;
- Construção das rotinas iniciais de ingestão para consolidar os dados em um repositório único de trabalho;
- Entregável de Valor: Pipelines de ingestão funcionando para as fontes internas, com uma base unificada inicial e um mapa de dados documentado.

## Fase 3 - Tratamento dos Dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Padronizar e consolidar os dados extraídos das fontes internas, corrigindo inconsistências e estruturando um modelo confiável para que os indicadores sejam calculados de forma consistente e auditável

## Principais Atividades:

- Limpeza e normalização de campos (nomes, datas, status, centros de custo/áreas, diretoria, tipo de contrato);
- Tratamento de dados faltantes e inconsistências (ex.: datas inválidas);
- Construção do modelo consolidado para análise, separando adequadamente CLT e PJ, mas permitindo visão integrada quando necessário;
- Entregável de Valor: Base curada e padronizada pronta para consumo no BI, com regras documentadas de tratamento e integração, garantindo consistência para cálculo dos KPIs.

## Fase 4 - Desenvolvimento da dashboard

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Transformar a base consolidada em uma visualização clara e acionável, com uma visão executiva permitindo análises de tendência e investigações com rapidez.

## Principais Atividades:

- Definição do layout e experiência do usuário do BI, estruturando a navegação em duas telas (KPIs principais e sub-KPIs) e alinhando o padrão visual à identidade da Pitzi;
- Implementação de filtros e cortes analíticos para análises comparativas (período, diretoria, área, tipo de vínculo CLT/PJ) ;
- Desenvolvimento do executável para rodar o pipeline de atualização (extração/atualização da base) de forma simples;
- Entregável de Valor: Dashboard interativa conectada à base integrada, com página de KPIs principais e de sub-KPIs.

## Fase 5 - Validação e Documentação Final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da Dashboard para uso contínuo pela equipe da Pitzi.

## Principais Atividades:

- Validação com a equipe da Pitzi sobre a solução;
- Documentação do processo de construção da Dashboard;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Principais Objetivos

<!-- image -->

<!-- image -->

## Base Única e Confiável de Dados de RH

Consolidar e padronizar as informações internas do RH, conectando as fontes oficiais (CLT no DP e  PJ  na  Hero)  e  eventuais  planilhas,  reduzindo  duplicidades  e  inconsistências.  O  objetivo  é substituir o cenário de múltiplas bases paralelas por um fluxo de dados rastreável e repetível, onde  cada  indicador  tenha  origem  clara,  regras  definidas  e  atualizações  sem  depender  de conferências manuais em várias planilhas.

## Indicadores Automatizados e Gestão Contínua via Dashboard

Implementar  um  dashboard  com  KPIs  principais  e  sub-KPIs  de  RH,  alimentado  pela  base tratada,  para  permitir  acompanhamento  recorrente  de  headcount,  turnover  e  dinâmicas  de contratação. A ideia  é  transformar  o  monitoramento  em  rotina  de  gestão,  garantindo visibilidade rápida, leitura confiável e capacidade de identificar tendências e pontos de atenção sem o esforço manual que hoje inviabiliza a continuidade.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 1 Consultor de Dados por 11 semanas

- Graduando Engenheiro Politécnico da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Pitzi :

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

A Klabin, maior produtora de celulose do Brasil, enfrentava um gargalo estratégico que gerava grande frustração interna: seu processo de análise decisória era sobrecarregado por esforço manual e retrabalho recorrente. A equipe dedicava 10 horas semanais a extrair e tratar dados, um tempo valioso que era desviado de atividades estratégicas, criando um sentimento de estagnação e retardando a capacidade de resposta da empresa em um mercado dinâmico.

## Solução

Em parceria com a Klabin, foi desenvolvida uma nova capacidade de inteligência de negócios. Um script robusto em Python foi criado para automatizar 100% da captação, limpeza e transformação das bases de dados. Adicionalmente, três dashboards interativos no Power BI foram implementados, conectados diretamente ao script para fornecer atualizações contínuas e visualizações geográficas da área de atuação da empresa.

<!-- image -->

## Impacto &amp; ROI

A automação transformou o fluxo de trabalho, gerando um ambiente mais fluido e produtivo.

- Redução de 450 horas anuais de trabalho  manual,  redirecionando a equipe para atividades de maior valor estratégico.
- Aumento da agilidade e precisão na tomada de decisões, impulsionadas por dados atualizados e acessíveis em tempo real.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

Em plena expansão de franquias, a Chilli Beans estava sendo afogada por processos manuais em Excel para gerenciar dados de múltiplas plataformas. Essa abordagem não só gerava trabalho intenso e retrabalho, mas também criava um gargalo de frustração que impedia a obtenção de insights ágeis, deixando a liderança sem a visibilidade necessária para tomar decisões estratégicas de crescimento com rapidez e segurança.

## Solução

Foi criada uma solução de inteligência de negócios centralizada através de dashboards consolidados no Power BI. A solução unificou dados de CRM (faturamento, lucro) e da plataforma DITO (redes sociais, descontos), desenvolvendo métricas cruzadas para extrair insights estratégicos de forma automática e contínua.

<!-- image -->

## Impacto &amp; ROI

A centralização das informações fortaleceu  a  cultura  Data-Driven  na Chilli Beans, permitindo um acompanhamento fluido e integrado do desempenho da rede.

- Maior  agilidade  e  assertividade nas  decisões  para  impulsionar  o crescimento da rede de franquias.
- Diminuição de custos operacionais com a eliminação de retrabalho e processos manuais.

<!-- image -->

## Prototipagem inicial do projeto

<!-- image -->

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 20/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Transformar o acompanhamento de pessoas de um processo manual para uma rotina sustentável e automatizada, com um painel único de indicadores

<!-- image -->

## Investimento

5x R$4.700,00

Total: R$23.500

## itzi

<!-- image -->

## Entregas principais

- Dashboard com os principais KPI's do RH
- Documentação para futuras manutenções

Condição: Aprovação verbal até 10/03/2026 e assinatura do contrato até 01/04/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenadora de Negócios

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

## Próximos Passos:

- Aprovação Verbal até data estipulada
- Coleta de informações por meio do formulário
- Validação jurídica da minuta contratual
- Assinatura do contrato pelos representantes

<!-- image -->