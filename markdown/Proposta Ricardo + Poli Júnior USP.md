<!-- image -->

## Automação da Coleta de Dados para Pesquisa de Mestrado (IPO Performance)

Proposta de Parceria: Desenvolvimento de dois fluxos de extração automatizada, consolidação dos dados financeiros pré e pós-IPO e entrega de base estruturada em Excel pronta para uso em software estatístico.

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Ricardo está desenvolvendo sua dissertação de mestrado em Finanças (FGV), com foco na análise de  performance  de  empresas  no  período  pós-IPO.  O  estudo  exige  a  coleta  de  informações financeiras e contábeis de aproximadamente 150 a 200 empresas, considerando dados anteriores à abertura de capital e até três anos após o IPO.

As  informações  estão  disponíveis  em  diferentes  fontes  -  principalmente  Economatica  (ou Fundamentus)  para  dados  pós-IPO  e  CVM  para  prospectos  e  informações  pré-IPO.  A  coleta atualmente  é  um  processo  manual,  empresa  por  empresa,  envolvendo  acesso  às  plataformas, extração dos dados e consolidação em planilhas para posterior tratamento estatístico.

<!-- image -->

dojun!

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Embora as informações sejam acessíveis, o principal desafio está no volume e na operacionalização manual do processo. Considerando aproximadamente 10 minutos por empresa, o esforço total pode ultrapassar 30 horas apenas para a extração inicial - sem considerar validação e organização.

Principais razões para atuar sobre esse problema:

- Escala  operacional  elevada:  150-200  empresas  com  múltiplas  métricas  financeiras  e  recortes temporais.
- Risco de erro humano: Coleta manual aumenta inconsistências e retrabalho.
- Impacto no cronograma acadêmico: A extração consome tempo estratégico que deveria ser dedicado à análise estatística e desenvolvimento da tese.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

Propomos  o  desenvolvimento  de  uma  solução  estruturada  de  extração  automatizada  de  dados, contemplando as duas principais frentes do projeto: dados pré-IPO (CVM) e dados pós-IPO (Economatica ou Fundamentus).

O projeto envolverá a análise técnica das plataformas para definição da melhor abordagem de extração (requisições  diretas,  scraping  estruturado  ou  automação  via  browser,  quando  necessário),  garantindo viabilidade técnica e integridade dos dados. A solução será desenhada para executar a coleta de forma estruturada, padronizando o output em planilhas organizadas conforme modelo definido em conjunto.

Além da automação, entregaremos os dados consolidados em formato pronto para uso estatístico (Excel estruturado por empresa ou base consolidada única), reduzindo drasticamente o tempo operacional do pesquisador e permitindo foco integral na modelagem econométrica e validação dos resultados.

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Fases do Projeto

<!-- image -->

<!-- image -->

<!-- image -->

## Fase 1 - Extração dos Sites (2 semanas)

## Módulos

## Fundamentus Fundamentus

CVM

Yahoo Finance

<!-- image -->

## Fundamentus / CVM

## Informações extraídas - Dados Abertos (Ficheiros DFP) Principais Informações:

- Ativo Total e Passivo Total
- Lucro Líquido
- EBIT (Resultado Operacional)
- Receita Líquida
- Patrimônio Líquido
- Depreciação e Amortização

<!-- image -->

## Fase 1 - Extração dos Sites (2 semanas)

## Módulos

Fundamentus Fundamentus

## CVM

Yahoo Finance

<!-- image -->

<!-- image -->

CVM

## Informações extraídas - Dados Abertos (Ficheiros FRE): Principais Informações:

- Lista de nomes dos membros do Conselho de Administração.
- Classificação de cada membro (Independente: Sim/Não).
- Banco Central do Brasil (Portal IF.data):
- Lucro Líquido (para bancos estrangeiros e não listados).
- Ativo Total (para bancos estrangeiros e não listados).
- ROE e ROA calculados pelo regulador (para validação).

<!-- image -->

## Fase 1 - Extração dos Sites (2 semanas)

## Módulos

Fundamentus Fundamentus

CVM

## Yahoo Finance

<!-- image -->

## Yahoo Finance / Google Finance (API/Library)

## Principais Informações:

- Preço de fecho da ação (último dia útil de cada ano).
- Número total de ações (Market Cap).
- Ticker oficial e setor de atuação.

<!-- image -->

## Entregas Principais

<!-- image -->

<!-- image -->

## Extração e Consolidação dos Dados Pós-IPO (Fundamentus)

Será  desenvolvido  um  mecanismo  automatizado  para  coleta  das  métricas  financeiras  e indicadores de performance das empresas no período pós-IPO (até 3 anos após abertura de capital).  A  solução  irá  envolver  extração direta das tabelas exportáveis (quando disponível em Excel). A entrega contemplará: Coleta padronizada das métricas definidas; Organização temporal  consistente  (ano  0,  ano  +1,  +2,  +3);  Consolidação  em  planilha  estruturada  por empresa ou base única consolidada; Validação amostral dos dados extraídos.

## Extração e Consolidação dos Dados Pré-IPO (CVM)

Será estruturado um fluxo de extração dos prospectos de IPO arquivados na CVM, visando capturar  informações  financeiras  anteriores  à  abertura  de  capital.  O  processo  envolverá: Identificação automatizada dos prospectos por empresa e ano; Extração das informações financeiras  relevantes;  Padronização  das  métricas  conforme  estrutura  da  base  pós-IPO; Consolidação em planilha compatível com a base principal do projeto.

<!-- image -->

## Equipe Dedicada à Fase 1 e Parceria

## 1 Consultor de Dados por 2 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto: Poli Júnior + Ricardo:

- Serão realizados reports semanais de pelo menos 30 minutos entre o stakeholder e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Fase 2 - Extração dos PDFs (4 semanas)

<!-- image -->

Download dos PDFs em Selenium (1) ETAPA 1

<!-- image -->

Entendimento dos Padrões de PDFs (1) ETAPA 2

<!-- image -->

Extração dos PDFs (2) ETAPA 3

<!-- image -->

## Etapa 1 - Download dos PDFs em Selenium

<!-- image -->

Objetivo Estratégico: Garantir captura completa e organizada dos documentos oficiais necessários para extração dos dados não estruturados, eliminando risco de omissão manual e assegurando rastreabilidade documental da pesquisa.

## Principais Atividades:

- Mapeamento automatizado dos links de Prospectos de IPO e Formulários de Referência (FRE) na base da CVM para todas as empresas da amostra.
- Desenvolvimento de robô em Selenium para navegação automatizada no portal da CVM, incluindo tratamento de paginação e filtros por ano.
- Download estruturado dos PDFs relevantes (Prospecto Definitivo e FRE - Secção 12 quando aplicável).
- Organização dos arquivos em repositório estruturado por empresa e ano de IPO.
- Entregável de Valor: Repositório estruturado contendo todos os PDFs de Prospecto e FRE organizados por empresa e ano, pronto para processamento automatizado..

## Etapa 2 - Entendimento dos Padrões de PDFs

<!-- image -->

Objetivo Estratégico: Garantir captura completa e organizada dos documentos oficiais necessários para extração dos dados não estruturados, eliminando risco de omissão manual e assegurando rastreabilidade documental da pesquisa.

## Principais Atividades:

- Mapeamento automatizado dos links de Prospectos de IPO e Formulários de Referência (FRE) na base da CVM para todas as empresas da amostra.
- Desenvolvimento de robô em Selenium para navegação automatizada no portal da CVM, incluindo tratamento de paginação e filtros por ano.
- Download estruturado dos PDFs relevantes (Prospecto Definitivo e FRE - Secção 12 quando aplicável).
- Organização dos arquivos em repositório estruturado por empresa e ano de IPO.
- Entregável de Valor: Repositório estruturado contendo todos os PDFs de Prospecto e FRE organizados por empresa e ano, pronto para processamento automatizado..

## Etapa 3 - Extração dos PDFs

Objetivo Estratégico: Transformar documentos não estruturados em base quantitativa utilizável, viabilizando análise econométrica sobre performance pós-IPO e influência de governança e estrutura acionária inicial.

## Principais Atividades:

- Desenvolvimento do parser automatizado para extração do Sumário Financeiro (Lucro, Ativo e demais métricas pré-IPO dos 3 anos anteriores).
- Extração estruturada do Quadro de Acionistas para identificação de presença de fundos de Private Equity e Venture Capital na estrutura inicial.
- Captura do Valor Contábil da Dívida e Capital Social inicial nos Comentários dos Administradores.
- Extração da composição do board na Secção 12 do FRE quando os dados estruturados estiverem incompletos.
- Entregável de Valor: Base estruturada em Excel contendo: Dados financeiros pré-IPO (3 anos anteriores); Identificação estruturada de presença de PE/VC; Indicadores de dívida e capital social inicial; Composição do board extraída do FRE quando aplicável. Base final validada e pronta para integração com os dados estruturados do projeto.

<!-- image -->

## Entregas

## Foco: Dados históricos "fechados" antes do IPO e detalhes de Governança.

## Principais Informações:

- Prospecto de IPO (Secções Específicas):
- Sumário Financeiro: Dados de Lucro e Ativo dos 3 anos anteriores ao IPO (Dados Pré-IPO).
- Comentários dos Administradores: Valor Contabilístico da Dívida e Capital Social inicial.
- Composição detalhada do board em anos onde os dados estruturados (CSV) estejam incompletos.
- Formulário de Referência (FRE - Secção 12):
- Quadro de Acionistas: Identificação de fundos de Private Equity ou Venture Capital (PE/VC) na estrutura inicial.

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 1 Consultor de Dados por 4 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto: Poli Júnior + Ricardo:

- Serão realizados reports semanais de pelo menos 30 minutos entre o stakeholder e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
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

## Lefosse Advogados

Da Busca Manual à Inteligência Jurídica em Escala

## Problema

O Lefosse enfrentava um gargalo estratégico na consulta e organização de documentos regulatórios da CVM , realizada manualmente por advogados em processos demorados , descentralizados e suscetíveis a erros . A ausência de automação gerava sobrecarga operacional, limitava a escalabilidade da inteligência jurídica e aumentava o risco de inconsistências em análises críticas, comprometendo eficiência e competitividade .

## Solução

Foi desenvolvida uma plataforma automatizada de extração , tratamento e organização de dados regulatórios, capaz de baixar, padronizar e estruturar mais de 194 mil documentos da CVM . A solução incluiu rotinas de extração recorrente, padronização de nomenclaturas, organização estruturada para reutilização jurídica e migração completa do código para o ambiente interno do Lefosse, garantindo autonomia, escalabilidade e base para futuras aplicações de IA.

<!-- image -->

## Impacto &amp; ROI

Economia  estimada  de ~R$580  mil  por  ano em horas de advogados seniores, com retorno  superior  a  9x  o  investimento já  no primeiro  ano,  além  de  ganhos  indiretos  em inovação e mitigação de risco.

- Redução de até 95% no tempo de coleta e organização de documentos.
- Aumento  da confiabilidade jurídica e mitigação de riscos operacionais.
- Fundação tecnológica para copilots jurídicos e inteligência regulatória contínua.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Brasif

Extração por PDFs e análises por Inteligência

## Problema

A Brasif enfrentava um processo manual e moroso para extrair e consolidar informações de faturas e boletos , consumindo esforço operacional constante e sem possibilidade de escala. A dependência de planilhas e lançamentos manuais no SAP impedia análises estratégicas sobre padrões de pagamento e comprometia a gestão financeira, além de desviar funcionários de atividades de maior valor.

## Solução

Desenvolvemos uma solução de automação inteligente, criando um script em Python integrado a um modelo de IA (Llama 4 Scout). O sistema foi arquitetado em quatro camadas lógicas para identificar fornecedores, classificar tipos de documento e extrair dados de forma autônoma, incluindo um mecanismo de fallback para PDFs baseados em imagem.

<!-- image -->

## Impacto &amp; ROI

A implementação do projeto equipou a empresa com uma nova capacidade estratégica. A eliminação completa das tarefas manuais de extração de dados para os documentos processados, liberando a equipe para atividades de maior valor analítico e garantindo a confiabilidade do processo automatizado.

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
5. Essa proposta comercial possui validade de 10 dias a contar da data de sua apresentação 27/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais - Módulo Fundamentus

## Entrega

Fundamentus: Base de dados financeira estruturada e consolidada, extraída dos DFPs, pronta para análise estatística.

## Investimento

2x R$1.125,00

Total: R$2.500

<!-- image -->

## Condições Comerciais - Módulo CVM

## Entrega

CVM: Base de dados financeira estruturada e consolidada, extraída dos DFPs, pronta para análise estatística.

## Investimento

2x R$1.125,00

Total: R$2.500

<!-- image -->

## Condições Comerciais - Módulo CVM

## Entrega

Yahoo Finance: Base de dados financeira estruturada e consolidada, extraída dos DFPs, pronta para análise estatística.

## Investimento

2x R$1.125,00

Total: R$2.500

<!-- image -->

## Condições Comerciais - Módulo PDFs

## Entrega

PDFs (B3): Base de dados financeira estruturada e consolidada, extraída dos DFPs, pronta para análise estatística.

## Investimento

2x R$4.250,00

Total: R$8.500

<!-- image -->

## Condições Comerciais

## Impacto

Automatização integral da coleta de dados financeiros, transformando um processo manual de alto volume em uma base estruturada pronta para análise estatística.

## Duração

6 Semanas

1 Analista e 1 Validador

<!-- image -->

Investimento

4x R$4.000,00

Total: 16.000

Condição: Aprovação verbal até 06/03/2026 e assinatura do contrato até 31/03/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenador de Negócios

Lucas Moreno

lucas.moreno@polijunior.com.br

(11) 94331-2006

Coordenador de Projetos

Guilherme Antunes

guilherme.antunes@polijunior.com.br

(62) 99147-7991

Representante de vendas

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

<!-- image -->