<!-- image -->

## Previsão de Demanda e Metas para Planejamento Comercial

Proposta de Parceria: Desenvolver um modelo preditivo para reduzir distorções e gerar projeções acionáveis e padronizadas para planejamento mensal e acompanhamento diário.

<!-- image -->

Dados &amp; IA por Poli Júnior

3 de março, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Aiqfome é um aplicativo de delivery com forte atuação em cidades do interior, onde o negócio é acompanhado com granularidade por cidade e sofre grande influência de sazonalidade , feriados ,  dias  fortes  da semana e campanhas .  Hoje,  o  time  de  Dados  da  Aiqfome atende toda a empresa e, por ser enxuto, precisa equilibrar a sustentação de soluções em produção com a evolução de novas iniciativas, o que limita o tempo disponível para aprimorar  modelos  críticos  de planejamento .  Hoje,  a  geração  de  metas  e  projeções  já  é  parte  do  processo interno  e  direciona  decisões  de  áreas  como  Comercial  e  Marketing,  mas  existe  oportunidade  de  tornar  esse processo mais robusto e confiável para sustentar decisões com maior previsibilidade.

Do  ponto  de  vista  técnico,  a  empresa  tem  uma  base bem estruturada :  dados  centralizados,  com  réplica  de produção quase em tempo real e camadas tratadas, permitindo que o foco do projeto esteja na melhoria do modelo preditivo e na validação das premissas com o negócio.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje, apesar de já existir um processo de projeções e desdobramento de metas por dia e por cidade, ele ainda depende  de  rotinas  bastante  manuais  e  de  conhecimento  concentrado  no  time  de  Dados.  Além  disso,  a assertividade do modelo atual não é clara e há indicativos de que ele não performa no nível necessário, o que aumenta  a  dependência  de  ajustes posteriores e  reduz  a confiabilidade das  projeções.  Como  o  modelo incorpora diferentes premissas (feriados, campanhas, dias-chave e cidades em lançamento), falta uma interface para  as  áreas  de  negócio  visualizarem  os  resultados,  entenderem  as  premissas  consideradas  e  explorarem cenários de forma prática, o que limita transparência e autonomia.

Por  fim,  a  solução  atual  está  focada  principalmente  em  metas  de GMV/pedidos e  não  contempla,  com  a granularidade  desejada, outras metas  relevantes (ex.: clientes ativos, lojas ativas, reativados/recorrentes, investimento  de  marketing  e  'Assinantes  D+'),  dificultando  uma  visão  mais  completa  para  planejamento  e tomada de decisão.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propõe desenvolver um modelo preditivo que, além de GMV e pedidos, incorpore as novas metas prioritárias para  a  aiqfome  -  como  clientes  ativos,  lojas  ativas,  clientes  reativados/recorrentes  e  variáveis  de investimento em marketing e cupons - com granularidade por dia e por cidade.

A  solução  inclui  uma  etapa  de  imersão  e  entendimento  das  variáveis  disponíveis  no  BigQuery,  seleção  e engenharia de features, testes e validação de modelos para elevar a assertividade e  reduzir a necessidade de ajustes manuais.

Como complemento, será entregue uma interface em Streamlit para que as áreas de negócio possam visualizar resultados ,  entender  premissas  e  simular  cenários  de  forma  simples,  garantindo  transparência  e  maior autonomia no uso das projeções. Por fim, o modelo será estruturado para expandir o cálculo das metas além de GMV/pedidos, contemplando indicadores priorizados pela aiqfome (ex.: clientes ativos, lojas ativas e reativados/recorrentes), mantendo governança e rastreabilidade das premissas utilizadas.

<!-- image -->

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Nossa Abordagem Proposta

<!-- image -->

Imersão no contexto ETAPA 1

<!-- image -->

Confecção do modelo ETAPA 5

<!-- image -->

ETAPA 2 Conexão dos dados

<!-- image -->

ETAPA 6 Tuning dos modelos e estudo dos resultados

<!-- image -->

Estudo estatístico dos dados ETAPA 3

<!-- image -->

Confecção da interface ETAPA 7

<!-- image -->

ETAPA 4 Engenharia de features

<!-- image -->

ETAPA 8 Validação e documentação

<!-- image -->

## Fase 1 - Entendimento do negócio e contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entender profundamente o processo atual de geração de metas/projeções da aiqfome, as regras de negócio e as metas prioritárias a serem previstas.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Aiqfome;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados do Big Query;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Conexão dos dados

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir o acesso estável e seguro às bases necessárias no BigQuery (GCP), consolidando as fontes em uma base analítica única.

## Principais Atividades:

- Levantamento e validação de acessos/permissões ao projeto GCP/BigQuery e definição do ambiente de trabalho;
- Mapeamento das tabelas-fonte e identificação das colunas necessárias para cada meta;
- Documentação do fluxo de dados e alinhamento com o time interno sobre rotina de atualização e manutenção;
- Entregável de Valor: Base analítica consolidada  e pipeline de extração/consulta documentado.

## Fase 3 - Estudo estatístico dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Entender o comportamento histórico das metas e variáveis por dia e cidade, identificando padrões, impactos de eventos para fundamentar a modelagem e aumentar a assertividade.

## Principais Atividades:

- Análise de qualidade dos dados: tratamento de faltantes, padronização de categorias, detecção de inconsistências e outliers;
- Análises de relação variável-alvo : correlações, testes comparativos entre grupos de cidades e sinais de variáveis que explicam melhor cada meta;
- Estudo de sazonalidade e calendário: efeito de feriados, períodos sazonais e eventos relevantes (incluindo feriados móveis e campanhas), comparando meses/anos.
- Entregável de Valor: Relatório de diagnóstico estatístico e preparação para modelagem, contendo: perfil dos dados, análises de tendência/sazonalidade e identificação de outliers e lacunas.

## Fase 4 - Engenharia de features

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Construir e selecionar as variáveis (features) que melhor capturam a dinâmica do negócio para aumentar a capacidade preditiva do modelo e reduzir erro nas metas projetadas.

## Principais Atividades:

- Padronização e enriquecimento das variáveis: normalização de categorias e criação de campos derivados;
- Codificação e preparação para ML: encoding de variáveis categóricas, escalonamento quando aplicável e definição da granularidade correta;
- Definição do dataset final e critérios de validação: divisão treino/teste e definição de métricas para avaliação do desempenho;
- Entregável de Valor: Dataset final para modelagem e documento consolidando as features.

## Fase 5 - Confecção do modelo

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Desenvolver e validar dois modelos: um modelo de clusterização para segmentar cidades/usuários em perfis de comportamento relevantes ao negócio, e um modelo de previsão para projetar as metas/indicadores priorizados com granularidade por dia e por cidade.

## Principais Atividades:

- Desenho e construção dos modelos: definição do escopo (alvos, granularidade dia/cidade, horizonte, atualização), criação de baselines e preparação do dataset final para treino;
- Treinamento e calibração : teste de algoritmos para clusterização e para previsão, ajuste de hiperparâmetros e refinamento iterativo com base em performance e aderência ao contexto;
- Validação e consolidação : avaliação de métricas, análise de desempenho em sazonalidades, tratamento de outliers e documentação dos modelos para entrega;
- Entregável de Valor: Pacote de modelos treinados e relatório de validação: entrega do modelo de clusterização, do modelo de previsão e dos artefatos reprodutíveis.

## Fase 6 - Tuning dos modelos e estudo dos resultados

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Otimizar e selecionar as versões finais dos modelos de clusterização e previsão, garantindo desempenho consistente, estabilidade e interpretabilidade.

## Principais Atividades:

- Tuning e otimização : ajuste fino de hiperparâmetros e seleção do melhor modelo (clusterização e previsão), equilibrando performance, estabilidade e interpretabilidade para o negócio;
- Estudo dos resultados : análise aprofundada dos outputs, com recortes por sazonalidade, feriados, campanhas, cidades novas e outros cenários críticos;
- Recomendações e critérios de aceite: definição de thresholds de qualidade, identificação de melhorias em features/dados/premissas e recomendações práticas de uso do modelo;
- Entregável de Valor: Relatório de performance e insights + modelos ajustados (versão final), contendo: métricas e comparativos com baseline, análise de erros, estabilidade e qualidade.

## Fase 7 - Confecção da interface

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Construir uma interface simples e intuitiva para que as áreas de negócio consigam visualizar as projeções e clusters, explorar recortes por dia e cidade, e interagir com premissas/cenários de forma prática.

## Principais Atividades:

- Requisitos e design : alinhamento com stakeholders (Dados/Comercial/Marketing/Operações), definição de telas, filtros e indicadores e desenho do fluxo de navegação;
- Implementação da interface : desenvolvimento em Streamlit das páginas e componentes (previsões por dia/cidade, visão de clusters, premissas/cenários), com tabelas e gráficos padronizados;
- Integração e testes : conexão com BigQuery e tabelas de saída dos modelos e ajustes de performance/validações;
- Entregável de Valor: Aplicação da Interface em Streamlit, conectada ao BigQuery e aos outputs dos modelos, com telas de visualização, filtros e parâmetros definidos, gráficos e tabelas padronizadas.

## Fase 8 - Validação e documentação final

<!-- image -->

## Duração: 2 Semanas*

Objetivo Estratégico: Validar a solução não só pela performance técnica, mas principalmente pelo impacto e usabilidade para as áreas que vão consumir as projeções, garantindo uma experiência clara, confiável e acionável para o negócio.

## Principais Atividades:

- Testes com usuários e jornadas reais: validação com stakeholders usando casos do dia a dia;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da equipe;
- Apresentação final do projeto;
- Entregável de Valor: Pacote de validação de cX e documentação de uso, contendo: guia de uso orientado a personas, critérios de aceite, playbook de interpretação e documentação técnica.

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Construir um modelo preditivo robusto para projeções por dia e por cidade, ampliando as metas monitoradas

Desenvolver  um  modelo  que  gere  previsões  consistentes  e  acionáveis  para  a  operação  da aiqfome,  mantendo  a  granularidade  necessária  do  negócio  (dia/cidade)  e  incorporando  os principais drivers (sazonalidade, feriados móveis, campanhas,  dias fortes  e  cidades  em lançamento). Além de volume e pedidos, o modelo deverá contemplar metas complementares priorizadas (ex.: clientes ativos, lojas ativas e reativados/recorrentes), permitindo  um planejamento mais completo e reduzindo necessidade de ajustes manuais recorrentes.

## Entregar uma solução transparente e utilizável pelo negócio, com rastreabilidade e autonomia operacional

Transformar a previsão em um ativo consumível pelas áreas, por meio de uma interface simples (ex.:  Streamlit)  e  documentação  estruturada,  garantindo  que  os  times  consigam  visualizar projeções,  interpretar  resultados  e  operar  a  solução  com  clareza.  O  objetivo  é  aumentar transparência  e  padronização  do  processo  e  reduzir  dependência  do  time  de  Dados  para explicações e execuções manuais.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 16 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Aiqfome :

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

## Hypera Pharma

Reduzindo Perdas Potenciais em R$ 375 Milhões Anuais com Previsão de Demanda Otimizada

## Problema

A Hypera, segunda maior farmacêutica do Brasil, enfrentava uma trajetória financeira insustentável. Embora seu modelo de previsão de demanda tivesse um erro médio ponderado de apenas 8.5%, essa métrica mascarava uma volatilidade crítica diante de sazonalidades e feriados. Para um faturamento anual de quase 8 bilhões, a consequência direta eram perdas anuais recorrentes de R$670 milhões devido a erros de planejamento, comprometendo a alocação de recursos e o posicionamento estratégico.

## Solução

Em uma parceria estratégica, foi desenvolvida uma solução de data science para transformar a capacidade de previsão da Hypera. A abordagem foi multifacetada: iniciou-se com um profundo estudo da base histórica para validar hipóteses e correlações estatísticas. Em seguida, um processo rigoroso de teste e refinamento de múltiplos algoritmos, incluindo redes neurais e séries temporais, foi executado para construir um modelo preditivo robusto, capaz de incorporar com precisão o impacto de feriados e outliers.

<!-- image -->

## Impacto &amp; ROI

- R$  375  milhões  de  potencial  de redução de perdas anuais.
- Redução de 4,77% do erro percentual absoluto médio (MAPE) ponderado por BU, significativamente  melhorando  a captura de sazonalidade .
- Habilitou  um  planejamento  mais resiliente,  evitando  o  despreparo das lojas em  períodos de alta demanda e fortalecendo a posição de liderança da Hypera no mercado.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Colgate-Palmolive

Desbloqueando R$ 309 Milhões em Valor Anual com Estratégia de Previsão Data-Driven

## Problema

A operação brasileira da ColgatePalmolive operava com uma cegueira estratégica: a ausência de informações estruturadas sobre as vendas finais ao consumidor (sell-out). Essa lacuna, em um faturamento de 5.5 bilhões, criava um ciclo vicioso e frustrante de excesso de estoque e incapacidade de suprir demanda, em que 12% de erro médio (MAPE) geravam custos anuais de R$ 660 milhões e deixava a equipe de planejamento em um estado constante de reação a problemas, em vez de antecipar oportunidades.

## Solução

Foi implementada uma transformação de ponta a ponta na gestão de dados da Colgate. Primeiramente, os dados de sell-out foram estruturados e enriquecidos, criando uma fonte única e confiável sobre a demanda real. Sobre essa base, foi desenvolvido um modelo preditivo de alta assertividade, customizado para o mercado brasileiro e capaz de incorporar variáveis macroeconômicas, como a inflação. Essa nova capacidade transformou o planejamento de reativo para proativo.

<!-- image -->

## Impacto &amp; ROI

A solução proporcionou insights estratégicos precisos e um planejamento  financeiro proativo  e assertivo.

- R$289  milhões de  potencial  de economia, sem considerar o ganho  de  receita  anual  para  a operação brasileira.
- Redução de 6,73% do erro percentual absoluto médio (MAPE), proporcionando um planejamento financeiro blindado a fatores externos. .

<!-- image -->

## Colgate-Palmolive Dados Externos (IBGE)

## Correlação baixa com sales value

<!-- image -->

## Correlação alta com sales value

<!-- image -->

## Colgate-Palmolive Dados Internos

## Erro médio absoluto de 1.33% na base de treino.

## ProphetForecastfor SHOWER GEL

<!-- image -->

<!-- image -->

<!-- image -->

## Colgate-Palmolive

## Etapas do Projeto

O projeto foi dividido nas seguintes etapas:

- Imersão no Contexto e Mapeamento de Dados - 1 semana
- Entendimento das informações recolhidas - 1 semana
- Estudo aprofundado da base de vendas - 2 semanas
- Determinação de indicadores externos e análise de viabilidade de extração. - 1 semana
- Confecção e treinamentos dos modelos de previsão - 3 semanas
- Teste de modelos e tuning de algoritmos - 2 semanas
- Documentação e Validação - 1 semana

O projeto teve uma duração de 11 semanas

## Equipe destinada ao Projeto

Foram alocados no projeto uma equipe com 2 analistas, 1 coordenador além da supervisão de um gerente

<!-- image -->

## ROI

.A solução proporcionou insights estratégicos precisos e um planejamento financeiro blindado contra fatores externos.

- Redução de 6,73% do erro percentual absoluto médio (MAPE), proporcionando um planejamento financeiro blindado a fatores externos.

<!-- image -->

Dados &amp; IA por Poli Júnior

## Protótipo da interface (link na imagem)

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 03/03/2025; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

mais assertivas dia cidade metas-chave

<!-- image -->

## Entregas principais

- Modelo preditivo  de clusterização e previsão
- Documentação para futuras manutenções

Condição: Aprovação verbal até 23/03/2026 e assinatura do contrato até 02/04/2026

<!-- image -->

## Investimento

7x R$12.114,28

Total: R$84.800

## Nosso Contato e Próximos Passos

<!-- image -->

Coordenadora de Negócios

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

Consultora de Negócios

Julia Iurkas

julia.iurkas@polijunior.com.br

(11) 93437-2967

Coordenador de Projetos

Lucas Reis

lucas.reis@polijunior.com.br

(11) 98058-5051

<!-- image -->

## Próximos Passos:

- Aprovação Verbal até data estipulada
- Coleta de informações por meio do formulário
- Validação jurídica da minuta contratual
- Assinatura do contrato pelos representantes

<!-- image -->

<!-- image -->