<!-- image -->

## Implementação de Gêmeos Digitais para Otimização Térmica na Ajinomoto

Proposta de Parceria: Desenvolvimento de gêmeos digitais para trocadores de calor prioritários da planta, incluindo modelagem térmica, análise de eficiência, cálculo de consumo energético ideal vs. real e geração de ferramenta de apoio à decisão para manutenção e otimização operacional.

<!-- image -->

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A  unidade  industrial  da  Ajinomoto  em  Limeira  opera  com  elevada  complexidade  operacional,  contando  com múltiplos trocadores de calor distribuídos ao longo do processo produtivo, incluindo sistemas críticos como préaquecedores e evaporadores ligados à cristalização. Os equipamentos possuem instrumentação parcial (sensores de  temperatura,  válvulas  de  controle,  setpoints),  com  dados historizados em  servidores  internos  e  alta frequência de aquisição (até 1 dado por segundo).

Atualmente, as intervenções em trocadores de calor seguem majoritariamente uma lógica reativa ou baseada em tempo de operação e janelas programadas de parada. Embora existam ferramentas de preditiva para saúde de ativos (vibração, temperatura estrutural), não há um modelo estruturado para monitoramento contínuo da eficiência térmica, consumo energético ou saturação operacional com base em modelagem físico-matemática do processo.

<!-- image -->

poli

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

A ausência de visibilidade contínua da eficiência térmica e da performance real dos trocadores de calor gera ineficiências operacionais e limita a capacidade de tomada de decisão baseada em dados.

## Principais problemas:

- Consumo excessivo de vapor devido a incrustações ou perda de eficiência não identificadas precocemente.
- Operação com válvulas saturadas (100%) sem atingir temperatura alvo, indicando subdimensionamento ou perda de performance.
- Manutenções baseadas em tempo ou reação, e não em condição real do equipamento.

## Por que é relevante atuar:

- Redução direta de custo energético (vapor utilidades).
- Aumento de previsibilidade operacional.
- Identificação de oportunidades de integração térmica e reaproveitamento energético.
- Mitigação de gargalos produtivos associados à cristalização.

<!-- image -->

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

Propõe-se a implementação de gêmeos digitais baseados em modelagem híbrida (físico-matemática + dados históricos)  para  os  principais  trocadores  de  calor  da  unidade,  iniciando  por  um  escopo  controlado  (~10 equipamentos prioritários).

O projeto consistirá na construção de modelos capazes de:

- Estimar eficiência térmica real em tempo quase real.
- Calcular consumo ideal vs. consumo real de vapor.
- Detectar degradação progressiva de performance.
- Simular cenários de aumento de placas, reaproveitamento energético e integração térmica.

Os modelos serão estruturados como conjuntos robustos de equações parametrizadas, integráveis ao sistema de  controle  ou  utilizáveis  via  ferramenta  analítica  periódica  (modelo  sob  demanda).  A  abordagem  será pragmática, sem dependência obrigatória de IA generativa ou modelos excessivamente complexos, mantendo foco em valor operacional real.

<!-- image -->

<!-- image -->

<!-- image -->

## O Caso de Negócio

## Benefícios e Considerações:

## Benefício 1 - Redução de Consumo de Vapor

Se cada trocador representar R$ 2 milhões/ano em custo energético:

Redução conservadora de 3% → R$ 60.000/ano Redução moderada de 5% → R$ 100.000/ano Redução agressiva de 8% → R$ 160.000/ano

## Benefício 2 - Otimização de Capacidade Produtiva

Evitando válvulas saturadas e limitações térmicas: Ganho  de  1%-2%  de  capacidade  efetiva  em  etapas críticas (ex.: cristalização).

Pode representar centenas de milhares de reais/ano em aumento de throughput.

## Premissas Consideradas:

- 10 trocadores de calor no escopo inicial.
- Potencial de redução conservadora de 3% a 8% no consumo de vapor associado.
- Custo energético industrial relevante (vapor como utilidade crítica).

## Cálculo:

R$ 1.000.000 de economia anual de recursos por ano. Cenário Moderado:

Observação: ganhos indiretos de capacidade e decisão de CAPEX não estão totalmente incorporados no cálculo acima.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Benefício 3 - Melhor Decisão de Investimentos Identificação de:

- Sobredimensionamento de placas.
- Oportunidades de integração térmica.
- Necessidade real de retrofit.

Evita CAPEX mal direcionado (potencial economia de R$ 200k-R$ 500k em decisões futuras mal calibradas).

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Nossa Abordagem Proposta

<!-- image -->

Imersão no Contexto (1) ETAPA 1

<!-- image -->

<!-- image -->

Conexão dos Dados (3*) ETAPA 2

Seleção de Modelos e Métricas de Avaliação (2) ETAPA 6

<!-- image -->

Gêmeos Digitais (TwinMaker) (3) ETAPA 3

<!-- image -->

<!-- image -->

Tratamento dos Dados (2) ETAPA 4

<!-- image -->

Teste de Modelos e Tuning de Algoritmos (2) ETAPA 7

Análise Exploratória (3) ETAPA 5

<!-- image -->

<!-- image -->

Dashboard de Acompanhamento (2) ETAPA 8

<!-- image -->

Análise de Resultados e Documentação de Insights (2) ETAPA 9

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir alinhamento entre negócio e dados, assegurando que o modelo seja desenvolvido com foco em impacto real e viabilidade operacional.

## Principais Atividades:

- Levantamento detalhado da arquitetura atual de automação incluindo tipos de sensores, quantidade por trocador e frequência de amostragem
- Mapeamento da topologia de dados até a nuvem: sensores → CLP → historiador → AWS IoT Core / SiteWise.
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Alinhamento com stakeholders sobre premissas, restrições e uso operacional do modelo.
- Entregável de Valor: Documento de entendimento do problema, escopo analítico definido e base
- consolidada inicial para análise.

## Etapa 2 - Conexão dos Dados

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Criar pipeline de dados escalável, auditável e robusto, garantindo consistência temporal e integridade das informações.

## Principais Atividades:

- Estruturação da ingestão de dados via *AWS IoT Core* para captura estruturada dos dados dos sensores.
- Modelagem de ativos industriais no *AWS IoT SiteWise*, organizando hierarquia de planta → área → trocador.
- Configuração de armazenamento histórico em *Amazon Timestream* para séries temporais de alta frequência.
- Armazenamento de dados brutos e estruturados em *AWS S3*, garantindo rastreabilidade e versionamento.
- Entregável de Valor: Pipeline estruturado na AWS com ingestão via IoT Core, ativos modelados no SiteWise, séries temporais no Timestream e armazenamento versionado no S3.

## Etapa 3 - Gêmeos Digitais (TwinMaker)

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Construir representação digital dinâmica do comportamento térmico real, permitindo monitoramento contínuo e diagnóstico automatizado.

## Principais Atividades:

- Criação das entidades digitais dos trocadores no *AWS IoT TwinMaker*, representando fisicamente cada ativo.
- Implementação dos modelos térmicos (balanço de energia, coeficiente global U, ΔT logarítmico).
- Adicionar os sensores ao gemeo digital e assegurar a assertividade das informações recebidas.
- Configuração de regras e alarmes inteligentes baseados em eficiência , saturação de válvulas e degradação progressiva.
- Entregável de Valor: Gêmeos Digitais implementados no AWS TwinMaker, integrados ao Timestream e SiteWise, com modelo térmico parametrizado e cálculos de eficiência real vs. ideal.

## Etapa 4 - Tratamento dos Dados

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Garantir que os modelos sejam treinados e calibrados com dados estatisticamente confiáveis e fisicamente coerentes.

## Principais Atividades:

- Análise de consistência das séries temporais no *Amazon Timestream*.
- Tratamento de ruídos, falhas de sensor e dados faltantes.
- Identificação de regimes estacionários válidos para modelagem térmica.
- Criação de rotinas automatizadas de limpeza armazenadas em ambiente AWS.
- Entregável de Valor: Base de dados tratada com remoção de ruídos, correção de inconsistências e definição de regimes operacionais válidos para modelagem.

## Etapa 5 - Análise Exploratória

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Identificar padrões estruturais de perda energética e ativos prioritários para intervenção.

## Principais Atividades:

- Análise de correlação entre variáveis críticas (vazão, ΔT, pressão, abertura de válvula).
- Cálculo da eficiência térmica histórica e identificação de baseline.
- Análise de degradação progressiva do coeficiente global U.
- Identificação de padrões de consumo excessivo de vapor.
- Entregável de Valor: Relatório analítico com baseline histórico de eficiência, correlações críticas e identificação de padrões de degradação térmica.

## Etapa 6 - Testes de Modelo

Objetivo Estratégico: Assegurar confiabilidade técnica e aderência física do modelo.

## Principais Atividades:

- Validação dos cálculos do modelo vs. dados reais armazenados no Timestream.
- Medição de erro estatístico (RMSE, MAPE).
- Testes em diferentes regimes operacionais.
- Validação técnica junto à equipe de utilidades.
- Relatório de validação com métricas de erro (MAPE, RMSE) e comparação entre
- Entregável de Valor: comportamento real e estimado.

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

## Etapa 7 - Finetuning e Ajustes de Alarmes

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Maximizar precisão operacional e confiabilidade da solução antes da exposição à operação.

## Principais Atividades:

- Ajuste fino de parâmetros térmicos dentro do TwinMaker.
- Refinamento de thresholds de alarmes.
- Redução de falsos positivos e falsos negativos.
- Testes de estabilidade da solução em ambiente AWS.
- Entregável de Valor: Versão final calibrada dos Gêmeos Digitais com parâmetros térmicos refinados e redução de falsos positivos nos alertas.

## Etapa 8 - Desenvolvimento da Dashboard

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Traduzir complexidade matemática em ferramenta visual estratégica para operação e diretoria.

## Principais Atividades:

- Construção da interface visual no *AWS Managed Grafana*, integrada ao TwinMaker.
- Criação de painéis de eficiência real vs. ideal.
- Visualização de consumo de vapor, score de saúde térmica e heatmaps.
- Desenvolvimento de módulo de simulação energética e financeira.
- Entregável de Valor: Dashboard desenvolvida no AWS Managed Grafana integrada ao TwinMaker, com visualização macro da planta e detalhamento por ativo.

## Etapa 9 - Validação e Documentação Final

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2* Semanas

Objetivo Estratégico: Garantir autonomia da equipe interna e segurança na utilização dos resultados.

## Principais Atividades:

- Documentação técnica e funcional do fluxo de dados, features e modelo para uso pelas áreas de negócio.
- Validação conjunta dos resultados com as áreas envolvidas.
- Ajustes finais com base no feedback do time.
- Entregável de Valor: Solução validada ponta a ponta (sensor → AWS → TwinMaker → Grafana), com revisão de compliance e segurança da informação.

## Entregas Principais

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Modelo de Gêmeo Digital Validado para Trocadores Prioritários

Será desenvolvido um conjunto de modelos matemáticos calibrados com dados históricos (3040 variáveis por ativo, frequência até 1 Hz), capazes de estimar eficiência térmica, necessidade ideal  de  vapor  e  desvios  operacionais.  O  modelo  será  validado  com  dados  reais  e  entregue documentado, com parâmetros ajustados para aplicação industrial.

## Ferramenta de Diagnóstico e Apoio à Decisão

Será disponibilizada uma ferramenta analítica (planilha estruturada ou ambiente dedicado) que permitirá:

- Inserção de dados recentes;
- Cálculo automático de eficiência real;
- Estimativa de perdas energéticas;
- Identificação de necessidade de intervenção;
- Simulação de cenários de melhoria térmica.

A  ferramenta  poderá  ser  integrada  ao  sistema  interno  ou  operada  sob  demanda,  conforme alinhamento com o time de automação.

## Requisições Necessárias

- Compliance: Acesso via ambiente virtual ou empréstimo de computadores .
- Acessos: Dados dos sensores e a conexão deles com o AWS.
- Dados: Tipos de sensores e quantidade.
- Ferramenta: AWS TwinMaker.
- Ferramenta: AWS IotCore.
- Ferramenta: Amazon Timestream.
- Ferramenta: AWS Grafana.
- Ferramenta: AWS SiteWise.
- Ferramenta: AWS S3.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 20 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Ajinomoto:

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

das Américas

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Grande Empresa de Peças Automotivas

Economizando R$1,2milhões/ano com aumento de disponibilidade e prevenção de falhas em ativos críticos

## Problema

Um dos principais players do setor automotivo enfrentava um cenário de manutenção puramente reativo em suas linhas de produção. A ausência de previsibilidade sobre quando uma máquina iria falhar resultava em paradas inesperadas e gargalos operacionais críticos. Além disso, a descentralização dos dados técnicos dificultava a identificação de indicadores de desgaste prematuro, gerando custos elevados com manutenções de emergência e perda de produtividade.

## Solução

Ao integrar dados de sensores e bases históricas, a solução funciona como um monitor de saúde contínuo dos equipamentos, fornecendo embasamento estatístico para intervenções técnicas estratégicas e eliminando paradas não planejadas, o que consolidou a transição de um cenário de manutenção reativo para um modelo inteiramente preditivo.

## Impacto &amp; ROI

A implementação garantiu alta previsibilidade operacional e a transição para uma  cultura datadriven.  Melhorando  a  capacidade  de planejamento operacional com previsões claras  de  disponibilidade dos ativos.

- R$1,2 Milhão de potencial de redução de perdas anuais.
- Redução de 40% de paradas não planejadas,  além  de  manutenção preventiva 65% mais efetiva.

<!-- image -->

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
- Redução de 6,73% do erro percentual absoluto médio (MAPE), proporcionando um planejamento financeiro blindado a fatores externos.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Grande Empresa de Seguros

Atingindo 95% de Assertividade e Economizando Mais de R$ 20 Milhões Anuais com Previsão de Demanda

## Problema

Uma das três maiores seguradoras do setor utilizava um processo manual para prever o volume mensal de cálculos, com uma assertividade inferior a 80%. Essa imprecisão gerava uma constante incerteza no planejamento de recursos e atrasos operacionais, resultando em um potencial de perdas anuais superior a R$ 20 milhões e um ambiente de estresse para as equipes de planejamento.

## Solução

Foi desenvolvida uma nova capacidade de previsão de alta performance. Um modelo preditivo em Python foi criado para estimar o volume de cálculos, utilizando métricas tarifárias, produção histórica e outros indicadores internos. A metodologia incluiu uma imersão completa no contexto do cliente e a entrega de documentação técnica para garantir autonomia e continuidade.

## Impacto &amp; ROI

A solução entregou um modelo preditivo  com  uma  assertividade  de 95% ,  transformando  o  planejamento operacional.

- Maior  previsibilidade  operacional e otimização de recursos, gerando uma  economia  anual  superior  a R$ 20 milhões .
- Redução  de  custos  operacionais associados à má alocação de recursos e a atrasos causados por previsões imprecisas.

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 26/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

Nossa equipe preparou uma prévia do que está por vir (link na imagem).

<!-- image -->

<!-- image -->

## Condições Comerciais - Gêmeo Digital

## Entrega

Modelo térmico no AWS TwinMaker que replica a performance real dos trocadores e gera alertas de eficiência.

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

10x R$8.000,00

Total: R$80.000

## Condições Comerciais - Dashboard

## Entrega

Painel no que consolida eficiência, consumo e alertas em visão integrada da planta.

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

4x R$5.000,00

Total: R$20.000

## Condições Comerciais

## Impacto

Transformação da gestão térmica da planta de reativa para preditiva, com impacto direto em eficiência energética e previsibilidade operacional.

<!-- image -->

## AJINOMOTO

Duração

20 Semanas

2 Analistas e 1 validador

<!-- image -->

<!-- image -->

Investimento

R$ 100.000,00

Total: 80.000 + 20.000

Desconto 5% (Pacote)

10x R$9.500,00

R$95.000

Condição: Aprovação verbal até 13/03/2026 e assinatura do contrato até 27/03/2026

## Nosso Contato e Próximos Passos

<!-- image -->

- (11) 94331 -2006

Lucas Moreno Pais

lucas.moreno@polijunior.com.br

(61) 92006-4331

Guilherme Antunes

guilherme.antunes@polijunior.com.br

(11) 95263-2845

Paulo Pastorelli

paulo.pastorelli@polijunior.com.br

<!-- image -->

<!-- image -->

<!-- image -->