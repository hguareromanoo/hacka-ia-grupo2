<!-- image -->

## Otimização de Acesso e Governança de Dashboards Power BI

Proposta de Parceria: Implementação de um Portal de Dashboards em Power Apps com autenticação corporativa, controle de permissões por usuário e integração segura com os relatórios Power BI existentes, permitindo escalabilidade de acesso com redução de custos de licenciamento.

<!-- image -->

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

O cliente da Nowcy vem ampliando o uso de dados para apoiar áreas comerciais e operacionais, com dashboards em Power BI sendo cada vez mais utilizados por times internos e vendedores externos. Atualmente, existem três dashboards  principais em  uso,  com expectativa  de crescimento ,  e  parte  deles  já  utiliza  controle  por  RLS  (Row-Level  Security)  para  restringir  a visualização conforme o perfil do usuário.

O modelo atual de acesso, porém, depende fortemente de licenças individuais de Power BI e de processos manuais para concessão de permissões via grupos de segurança no Entra ID. Isso cria um cenário  onde  o acesso  à  informação  é  limitado por  custo  de  licenciamento  e  por  esforço operacional, restringindo a democratização dos dados dentro da empresa.

<!-- image -->

<!-- image -->

oun!

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

O modelo vigente começa a se tornar um gargalo tanto financeiro quanto operacional.

Principais problemas identificados:

- Alto  custo  recorrente  com  licenças: O  gasto  atual  gira  entre  R$  800  e  R$  1.000  por  mês, mesmo com número limitado de usuários com acesso.
- Escalabilidade  limitada: Novos  usuários  não  recebem  acesso  facilmente  porque  cada  novo viewer implica aumento direto de custo.
- Processo  manual  e  pouco  eficiente  de  governança: Inclusão  de  usuários,  definição  de permissões e manutenção de acessos dependem de intervenções técnicas frequentes.

## Por que é crítico atuar agora:

- O custo cresce linearmente com o número de usuários
- Tempo técnico está sendo consumido com tarefas operacionais repetitivas
- A limitação de acesso reduz o potencial de uso estratégico dos dados pelas áreas de negócio

<!-- image -->

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A solução consiste na construção de um Portal Corporativo de Dashboards , desenvolvido em Power Apps, com os seguintes pilares:

- Autenticação corporativa via Azure AD
- Controle de acesso por perfil de usuário
- Integração com SharePoint List para gestão dinâmica de permissões
- Incorporação segura dos dashboards Power BI
- Modelo preparado para crescimento futuro de relatórios

O resultado é a transição de um modelo centrado em licenças individuais para um modelo de acesso controlado via aplicação corporativa, reduzindo custos e aumentando a governança.

## A empresa passará a ter:

- Acesso ampliado aos dashboards sem aumento proporcional de custo
- Redução significativa do tempo técnico gasto com gestão de acessos
- Estrutura preparada para escalar o uso de dados nas áreas de negócio
- Governança centralizada e auditável sobre quem acessa cada informação

<!-- image -->

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

<!-- image -->

## Nossa Abordagem Proposta

Imersão no ETAPA 1

<!-- image -->

Contexto (1)

Desenvolvimento da Landing Page (3) ETAPA 2

<!-- image -->

Integração de ETAPA 3

<!-- image -->

Dashboards (2)

Validação e ETAPA 4

<!-- image -->

<!-- image -->

Documentação Final (1)

<!-- image -->

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Criar uma visão clara e compartilhada do problema real, evitando soluções paliativas e garantindo que a arquitetura proposta resolva custo, governança e escalabilidade desde a raiz.

## Principais Atividades:

- Levantamento detalhado do cenário atual de uso do Power BI, licenças, perfis de usuários e fluxos de acesso
- Mapeamento dos dashboards existentes , regras de RLS e integrações atuais (Entra ID, SharePoint Lists e Power Apps já existentes)
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias. &gt;
- Entendimento dos perfis de usuários (internos, externos e vendedores) e necessidades de acesso
- Alinhamento com stakeholders técnicos e de negócio sobre expectativas de escala, segurança e governança
- Entregável de Valor: Documento de diagnóstico do ambiente atual com mapa de usuários, dashboards, regras de acesso e diretrizes técnicas para a solução alvo.

## Etapa 2 - Desenvolvimento da Landing Page

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Substituir o modelo baseado em licenças individuais por um modelo centralizado e controlado de acesso, permitindo ampliar o consumo de dados sem crescimento proporcional de custo.

## Principais Atividades:

<!-- image -->

- Desenvolvimento de uma landing page em Power Apps que funcionará como portal único de acesso aos dashboards
- Implementação de autenticação via Azure AD (Entra ID)
- Estruturação da lógica de permissões por usuário e por perfil de acesso
- Criação da experiência de navegação exibindo apenas os dashboards permitidos para cada usuário
- Entregável de Valor: Portal corporativo funcional em Power Apps com autenticação integrada e estrutura de controle de acesso preparada para expansão futura.

## Etapa 3 - Integração com Dashboards

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Garantir que os dados certos sejam acessados pelas pessoas certas, sem exposição indevida de informações e sem necessidade de licenças individuais por usuário final.

## Principais Atividades:

- Integração segura dos dashboards Power BI existentes ao portal de acesso
- Configuração de links de inserção (embed) com controle de segurança
- Validação das regras de RLS em conjunto com as permissões do portal
- Padronização do processo técnico para inclusão de novos dashboards no futuro
- Entregável de Valor: Dashboards integrados ao portal com modelo de governança replicável para novos relatórios.

## Etapa 4 - Validação e Documentação Final

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Assegurar que a solução seja estável, segura e sustentável, reduzindo dependência futura de times técnicos para manutenção e garantindo escalabilidade.

## Principais Atividades:

- Execução de testes funcionais com diferentes perfis de usuário
- Validação de segurança, permissões de acesso e performance
- Ajustes finais com base em feedback dos stakeholders
- Elaboração da documentação técnica e operacional da solução
- Entregável de Valor: Solução validada em produção com documentação técnica e guia operacional para uso e expansão.

## Entregas Principais

<!-- image -->

## Portal Corporativo de Acesso a Dashboards

Desenvolvimento de um aplicativo Power Apps integrado ao Azure AD, onde os  usuários  acessam  os  dashboards  de  forma  autenticada.  O  portal  exibirá apenas  os  relatórios  permitidos  para  cada  perfil,  funcionando  como  ponto único de acesso aos dados corporativos.

## Estrutura de Governança e Gestão de Permissões

Criação  da  base  de  controle  de  acessos  via  SharePoint  List  integrada  ao Power Apps e aos dashboards com RLS, permitindo que a própria  área  de negócio gerencie permissões de forma estruturada, reduzindo dependência técnica para operações do dia a dia.

<!-- image -->

<!-- image -->

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 1 Consultor de Dados por 7 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + NowCy:

- Serão realizados reports semanais de pelo menos 30 minutos entre os stakeholders e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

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

## Agenda

Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

## Condições Comerciais Condições Comerciais

<!-- image -->

<!-- image -->

## Condições Comerciais

<!-- image -->

<!-- image -->

1. No decorrer do projeto, serão realizadas reuniões entre a equipe da Poli Júnior e o cliente para coleta de dados, discussão do andamento do projeto e apresentação de resultados - o cliente se compromete em ter disponibilidade para tais encontros e troca de informações;
2. As atividades têm início e fim a partir das datas que serão estabelecidas no contrato, documento elaborado mediante a aprovação desta proposta por ambas as partes, Poli Júnior e cliente; 2.
3. As informações contidas nesta proposta são confidenciais, não devendo ser utilizadas ou apresentadas por qualquer outra pessoa sem o consentimento de ambas as partes; 3.
4. A equipe da Poli Júnior não trabalhará durante as semanas de prova da Escola Politécnica; 4.
5. Essa proposta comercial possui validade de 40 dias a contar da data de sua apresentação 05/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

Nossa equipe preparou uma prévia do que está por vir (link na imagem).

<!-- image -->

<!-- image -->

## Condições Comerciais

## Impacto

Redução de custo com licenças e liberação do uso estratégico de dados para mais áreas da empresa, com segurança e governança.

<!-- image -->

Duração

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

3x R$6.000,00

Total: R$18.000

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

Coordenador de Negócios

Lucas Moreno

lucas.moreno@polijunior.com.br

(11) 94331-2006

Coordenador de Projetos

Pedro Paraiso

pedro.paraiso@polijunior.com.br

(11) 94322-2345

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->