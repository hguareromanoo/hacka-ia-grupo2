<!-- image -->

## Estruturação Inteligente de Apontamentos Técnicos e Geração de Insights

Proposta de Parceria: A partir do histórico de ordens de manutenção e dos apontamentos dos técnicos, estruturar automaticamente os registros de falha e evoluir para insights que antecipem riscos e reduzam paradas, custos e impactos na produção.

<!-- image -->

Dados &amp; IA por Poli Júnior

23 de fevereiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Kepler Weber, a qual oferece soluções para armazenagem agrícola , possui um histórico consolidado de ordens de manutenção de suas máquinas no SAP desde 2015, geradas diariamente, cobrindo manutenções corretivas (emergenciais  e  planejadas)  e  preventivas.  Para  priorizar  esforços  e  proteger  a  continuidade  do  processo produtivo, as máquinas são classificadas por criticidade (A, B e C), sendo que as máquinas Classe A representam os  ativos  mais sensíveis à  parada  -  onde  a  indisponibilidade  tende  a  ter  maior impacto  operacional e financeiro .

Hoje,  a  principal  fonte  para  entender  o  que  ocorreu  e  como  foi  resolvido  está  nos apontamentos  textuais registrados por operadores e técnicos nas ordens, somados a campos estruturados (datas, tipo de manutenção, duração de parada, etc.). Parte das análises já é feita manualmente para apoiar decisões de manutenção, mas esse trabalho demanda tempo e depende de interpretação humana .

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje, mesmo com um histórico robusto a tomada de decisão ainda é majoritariamente reativa : a falha ocorre e o time atua após isso. O desafio é que a previsibilidade ainda não está estruturada ;  ou seja, falta um modelo que use  o histórico para  estimar risco  de  falha , recorrência e evolução do  problema  antes  da  parada  funcional, permitindo  agir  antes  do  impacto  maior  no  processo.  Além  disso,  uma  parte  essencial  do  histórico  está  em descrições textuais feitas por técnicos e operadores, dificultando transformar experiência acumulada em uma base consistente para aprendizado e modelagem.

## Porque isso é relevante:

- Impacto  direto  em custo e continuidade operacional:  paradas  em  máquinas  Classe  A  podem  cessar  etapas críticas, aumentar custo e afetar margem;
- Perda de oportunidade de antecipação : sem previsibilidade, decisões como troca planejada, estoque de peças e priorização preventiva acabam sendo feitas tarde demais, elevando risco de falhas mais graves em sequência.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propõe desenvolver um projeto com os 5 principais grupos de máquinas de Classe A, com foco em estruturar e analisar o histórico de  ordens  de  manutenção  para  gerar  insights  sobre  o  comportamento  das falhas  e  apoiar  a  priorização  das  ações  de  manutenção.  Para  viabilizar  essa  análise  com  qualidade,  a IA entra como etapa  habilitadora :  padronizar  e  estruturar  os  textos  dos  técnicos.  Com  esses  campos  estruturados integrados aos dados do SAP (datas, duração de parada, equipamento, etc.), realizamos uma análise exploratória para identificar padrões de recorrência ,  concentração de causas/componentes, eventos críticos e diferenças de comportamento entre grupos de máquinas, traduzindo esses achados em recomendações práticas .

## O que a Kepler Weber poderia fazer com essa solução:

- Antecipar falhas e planejar intervenções com mais precisão: prever risco de ocorrência e identificar recorrência para decidir entre agir antes da quebra ou programar manutenção no melhor momento;
- Aprimorar  o planejamento e  a padronização da  manutenção,  utilizando  os  insights  para  revisar  rotinas, melhorar registros técnicos, orientar estoques de peças e direcionar análises de falha com maior assertividade.

<!-- image -->

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Módulos do Projeto

<!-- image -->

## MÓDULO 1

Inteligência Artificial para Estruturação de Apontamentos Técnicos

<!-- image -->

MÓDULO 2

Análise Exploratória e Geração de Insights em Manutenção

<!-- image -->

## Módulo 1 - Inteligência Artificial

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Entregas Principais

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

Objetivo Estratégico: Entendimento profundo do processo atual e das necessidades do time da Kepler Weber

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Kepler Weber;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados e ao SAP;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Definição do Padrão de Estruturação

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Definir o padrão único que será usado para transformar os apontamentos textuais dos técnicos em dados estruturados e comparáveis, garantindo consistência para construção do dataset.

## Principais Atividades:

- Mapear as informações-chave que precisam virar coluna (ex.: sintoma, componente, modo de falha, ação executada, observações);
- Analisar uma amostra de apontamentos para levantar termos recorrentes e criar a taxonomia inicial dos principais problemas;
- Definir o formato padrão de saída (colunas ou JSON), incluindo critérios de 'campo vazio', 'valor inválido' e 'nível de confiança'/sinalização para revisão;
- Entregável de Valor: Dicionário de Estruturação contendo taxonomia inicial e regras de padronização.

## Fase 3 - Pipeline de Extração com IA

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Automatizar a transformação do texto técnico em campos estruturados, com padronização consistente e rastreável.

## Principais Atividades:

- Implementar o método de extração via LLM/script para leitura dos relatórios;
- Construir tabela estruturada versionada (texto original + campos extraídos + metadados);
- Implementar pós-processamento : normalização, correção de variações e mapeamento para taxonomia;
- Entregável de Valor: Pipeline de estruturação que gera uma tabela ou JSON com os campos do schema para as ordens de máquinas de Classe A

## Fase 4 - Execução em lote e dataset final

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Processar todo o histórico de ordens das máquinas de Classe A e entregar a base estruturada pronta para análises e geração de insights.

## Principais Atividades:

- Rodar a extração em lote para todo o histórico Classe A (desde 2015);
- Tratar bordas : textos muito curtos, textos muito longos, ruído, duplicatas, registros incompletos;
- Produzir relatório : volume processado, taxa de completude, categorias mais frequentes, erros comuns;
- Entregável de Valor: Dataset estruturado das máquinas de Classe A e relatório consolidado de cobertura e qualidade.

## Fase 5 - Validação e documentação final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras da solução.

## Principais Atividades:

- Validação com a equipe da Kepler Weber sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da equipe;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções.

## Módulo 1 - Inteligência Artificial

## Agenda

Nossa Abordagem Proposta

## Entregas Principais Entregas Principais

<!-- image -->

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Padronizar automaticamente os apontamentos textuais dos técnicos

Este  objetivo  busca  transformar  os  registros  textuais  das  ordens  de  manutenção  -  hoje preenchidos de forma livre e com diferentes níveis de detalhe - em uma estrutura padronizada e comparável.  Na  prática, a IA será utilizada  para  interpretar  os  apontamentos  e  extrair informações  relevantes,  como  sintoma  observado,  componente  afetado,  tipo  de  falha  e  ação executada, reduzindo ambiguidades e variações de linguagem entre técnicos. Isso permite que o  conhecimento  operacional,  hoje  disperso  em  texto,  passe  a  ser  organizado  de  forma  mais consistente para uso analítico.

## Construir uma base confiável para análise de manutenção

Além de padronizar os textos, este módulo tem como objetivo consolidar uma base estruturada e  confiável,  integrada  ao  histórico  de  ordens  do  SAP,  para  viabilizar  análises  em  escala.  Isso significa  criar  um  dataset  em  que  as  informações  extraídas  dos  apontamentos  possam  ser relacionadas com dados como tipo de manutenção, datas, duração de parada, etc. O resultado é uma  base  mais  robusta,  que  reduz  esforço  manual  de  interpretação  e  sustenta  as  análises exploratórias do projeto com maior consistência.

## Módulo 2 - Geração de Insights

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Entregas Principais

<!-- image -->

## Nossa Abordagem

<!-- image -->

<!-- image -->

|                    | Semanas1-2   | Semanas3-4   | Semanas5-6   |
|--------------------|--------------|--------------|--------------|
| Imersão nocontexto | 1 semana     |              |              |
| Tratamentodedados  |              | 3 semanas    |              |
| Geração deinsights |              |              | 4 semanas    |
| ReportsSemanais    |              |              |              |

## Nossa Abordagem

<!-- image -->

<!-- image -->

## Fase 1 - Entendimento do negócio e contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo do processo atual e das necessidades do time da Kepler Weber

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Kepler Weber;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados e ao SAP;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Tratamento de Dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Avaliar a qualidade, completude e comportamento estatístico dos dados disponíveis.

## Principais Atividades:

- Análise de qualidade dos dados do SAP: tratamento de faltantes, padronização de categorias, detecção de inconsistências e outliers;
- Verificar consistência temporal das séries (falhas de histórico, quebras, mudanças de padrão);
- Explorar distribuições e sazonalidades dos 11 principais tipos de falha listado (eixos, circuito pneumático, mesas, unidades de controle, circuito de refrigeração, etc)
- Entregável de Valor: Relatório de diagnóstico estatístico e base analítica preparada para geração de insights.

## Fase 3 - Geração de insights

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Identificar e traduzir padrões de comportamento, concentração de falhas, recorrência e eventos críticos entre os 5 principais grupos de máquinas (dobradeiras, corte a laser, perfiladoras, etc), gerando insights acionáveis para apoiar decisões de manutenção e operação.

## Principais Atividades:

- Realizar diagnóstico descritivo pelos 5 grupos prioritários (volume de ordens, perfil de manutenção, tempo de parada e criticidade relativa)
- Analisar recorrência e repetição de problemas por máquina/componente, incluindo intervalos médios entre ocorrências.
- Identificar padrões temporais (picos, sazonalidade e tendências) e diferenças de comportamento entre grupos de máquinas.
- Entregável de Valor: Relatório Executivo de Insights + Plano de Ação Priorizado, com comparativos entre grupos, principais padrões identificados e recomendações práticas de atuação.

## Fase 4 - Validação e documentação final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras da solução.

## Principais Atividades:

- Validação com a equipe da Kepler Weber sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da equipe;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções.

## Módulo 2 - Geração de Insights

## Agenda

Nossa Abordagem Proposta

## Entregas Principais Entregas Principais

<!-- image -->

## Principais Objetivos

<!-- image -->

<!-- image -->

## Identificar padrões e diferenças de comportamento entre grupos de máquinas

<!-- image -->

Este objetivo foca em analisar comparativamente os grupos de máquinas (por exemplo, corte a laser,  perfilamento  e  dobradeiras)  para  entender  como  as  falhas  se  comportam  em  cada contexto.  A  partir  da  base  tratada  e  estruturada,  a  análise  exploratória  buscará  evidenciar padrões como recorrência de problemas, concentração de falhas em componentes específicos, eventos  críticos  e  comportamento  ao  longo  do  tempo,  permitindo  visualizar  diferenças relevantes entre grupos e identificar onde estão os principais focos de atenção operacional.

## Traduzir dados em recomendações práticas para priorização da manutenção

Mais  do  que  descrever  o  histórico,  este  objetivo  busca  converter  os  achados  da  análise  em direcionamentos práticos para manutenção e operação. Com base nos padrões identificados, será  possível  priorizar  ações  sobre  grupos,  máquinas,  componentes  e  tipos  de  falha  de  maior impacto,  além  de  apoiar  revisões  de  rotina,  foco  de  análise  de  falhas  e  melhoria  de  registros técnicos.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 1 Consultor de Dados por 11 ou 10 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Kepler Weber:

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

## Grande Empresa de Tênis

## Problema

Uma das cinco maiores empresas globais de calçados definia a grade de tamanhos de seus produtos com base em um processo manual e impreciso em Excel. Essa metodologia ultrapassada gerava um desequilíbrio crônico no estoque: excesso de produtos em tamanhos de baixa procura, resultando em capital parado e queima de margem em liquidações, e falta de estoque nos tamanhos mais vendidos, causando perda direta de vendas e frustração nos clientes.

## Solução

Para substituir a intuição por inteligência de dados, foi desenvolvida uma análise avançada em Python para decodificar a real curva de demanda. Utilizando dados históricos de vendas, a solução aplicou modelos estatísticos para identificar com alta precisão a participação de cada tamanho no mix de vendas por produto e região. O resultado foi um guia claro e datadriven para a estruturação de pedidos de compra e distribuição.

<!-- image -->

## Impacto &amp; ROI

A transição para uma análise de dados equipou  a  empresa  com  uma  nova capacidade para otimizar suprimentos e impulsionar a receita.

- Potencial de aumento do faturamento  ao  evitar  perdas  de vendas por falta de estoque  e redução de custos de excesso.
- Capacidade  de  estruturar  pedidos de compra com assertividade, garantindo que o produto, no tamanho certo,  estivesse  no  lugar certo, maximizando a eficiência.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

A Zoetis, líder em saúde animal, operava com uma lacuna de conhecimento que gerava incerteza em suas estratégias: a falta de uma compreensão aprofundada sobre o comportamento de compra de seus clientes. Hipóteses de negócio sobre pareamento de produtos e gestão de estoque permaneciam sem validação, deixando as equipes de marketing e vendas com a sensação de estarem operando no escuro, sem a confiança necessária para criar campanhas realmente eficazes.

## Solução

Foi conduzida uma análise detalhada da cesta de produtos da Zoetis, criando indicadores de paridade (presença, confiança e alavancagem) para um entendimento granular das associações de compra. Complementarmente, foi implementada uma análise de séries temporais para gerar projeções de demanda para produtos específicos, capacitando a empresa com uma visão preditiva para o planejamento.

<!-- image -->

## Impacto &amp; ROI

O projeto entregou insights acionáveis que fortaleceram a estratégia comercial da Zoetis.

- Maior assertividade na criação de campanhas de marketing e planos de ação, explorando o pareamento de produtos.
- Melhor gerenciamento de estoque  futuro,  permitindo  uma alocação de recursos mais estratégica e alinhada às projeções de demanda.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

A equipe da Brasif estava sobrecarregada com um processo manual de extração de dados de documentos fiscais, uma tarefa lenta, repetitiva e suscetível a erros.

## Solução

Desenvolvemos uma solução de automação inteligente, criando um script em Python integrado a um modelo de IA (Llama 4 Scout). O sistema foi arquitetado em quatro camadas lógicas para identificar fornecedores, classificar tipos de documento e extrair dados de forma autônoma, incluindo um mecanismo de fallback para PDFs baseados em imagem.

<!-- image -->

## Impacto &amp; ROI

A implementação do projeto equipou a empresa com uma nova capacidade estratégica. A eliminação completa das tarefas manuais de extração de dados para os documentos processados, liberando a equipe para atividades de maior valor analítico e garantindo a confiabilidade do processo automatizado.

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 23/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais - Módulo 1

## 【EPLERWEBER?

Equipe e tempo

1 consultor por 11 semanas

Investimento

8x R$2.843,75

Total: R$22.750

## Impacto

Transformar registros técnicos despadronizados em uma base estruturada e confiável, reduzindo esforço manual de interpretação e aumentando a qualidade das informações.

<!-- image -->

## Condições Comerciais - Módulo 2

## 【EPLERWEBER?

Equipe e tempo

1 consultor por 10 semanas

Investimento

8x R$2.593,75

Total: R$20.750

## Impacto

Aumentar a assertividade na priorização da manutenção ao identificar os grupos máquinas, de componentes e padrões de falha que mais impactam a operação.

<!-- image -->

## Condições Comerciais - Módulos 1 e 2

## EPLERWEBER'

## Investimento

8x R$4.906,25 9%

Total: R$39.250

## Impacto

Aumentar a assertividade na priorização das ações de manutenção entre os grupos de máquinas

8x R$5.437,5

Total: R$43.500

<!-- image -->

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenadora de Negócios

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

Consultor de Negócios

Henrique Romano

henrique.romano@polijunior.com.br

(11) 96401-1411

Analista Sênior

Arthur Okada

arthur.okada@polijunior.com.br

(11) 98058-5051

<!-- image -->

## Próximos Passos:

- Aprovação Verbal até data estipulada
- Coleta de informações por meio do formulário
- Validação jurídica da minuta contratual
- Assinatura do contrato pelos representantes

<!-- image -->