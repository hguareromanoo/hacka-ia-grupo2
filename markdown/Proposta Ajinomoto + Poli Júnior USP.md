<!-- image -->

## Desenvolvimento de Modelo de Previsão para Otimização Térmica na Ajinomoto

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

Será  desenvolvido  um  modelo  preditivo  de  eficiência  térmica  e  consumo  energético  para  os trocadores  de  calor  da  planta,  utilizando  dados  históricos  e  variáveis  operacionais  críticas (temperaturas, vazões, pressões, abertura de válvulas e regime de operação).

A  solução  terá  como  objetivo  estimar  a  performance  ideal  versus  real,  identificar  degradação progressiva, prever perda de eficiência e antecipar necessidade de intervenção, transformando dados  operacionais  em  inteligência  preditiva  aplicada  à  redução  de  consumo  energético  e aumento da confiabilidade operacional.

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Nossa Abordagem Proposta

<!-- image -->

<!-- image -->

Imersão no Contexto (1) ETAPA 1

Tratamento dos Dados (2) ETAPA 2

<!-- image -->

ETAPA 4 Seleção de Modelos e

<!-- image -->

Métricas de Avaliação (2)

Análise Exploratória e ETAPA 3

<!-- image -->

Engenharia de Features (3)

ETAPA 5 Teste de Modelos e Tuning de Algoritmos (2)

<!-- image -->

ETAPA 6 Implementação no Ambiente Ajinomoto (1)

<!-- image -->

ETAPA 7 Análise de Resultados e Documentação de Insights (2)

<!-- image -->

+

poli junior

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir que o modelo preditivo seja construído com aderência total à realidade operacional e às prioridades estratégicas da planta.

## Principais Atividades:

- Entendimento aprofundado do processo térmico, operação dos trocadores e lógica atual de manutenção.
- Mapeamento das variáveis disponíveis (temperatura, vazão, pressão, abertura de válvula, regime operacional).
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Identificação das principais dores do negócio (consumo excessivo de vapor, perda de eficiência, paradas).
- Alinhamento com áreas de engenharia, utilidades e operação sobre critérios de sucesso do projeto.
- Entregável de Valor: Documento de entendimento técnico-operacional consolidando escopo, variáveis críticas, hipóteses iniciais e definição clara do problema a ser modelado.

## Etapa 2 - Tratamento dos Dados

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Garantir que os modelos sejam treinados e calibrados com dados estatisticamente confiáveis e fisicamente coerentes.

## Principais Atividades:

- Análise de consistência das séries temporais.
- Tratamento de ruídos, falhas de sensor e dados faltantes.
- Identificação de regimes estacionários válidos para modelagem térmica.
- Criação de rotinas automatizadas de limpeza armazenadas.
- Entregável de Valor: Base de dados tratada com remoção de ruídos, correção de inconsistências e definição de regimes operacionais válidos para modelagem.

## Etapa 3 - Análise Exploratória e Engenharia de Features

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
- Relatório analítico com baseline histórico de eficiência, correlações críticas e
- Entregável de Valor: identificação de padrões de degradação térmica.

## Etapa 4 - Seleção de Modelos e Métricas de Avaliação

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Selecionar o modelo que ofereça melhor equilíbrio entre precisão, robustez e aplicabilidade operacional.

## Principais Atividades:

- Teste comparativo entre abordagens (regressão multivariada, modelos baseados em árvore, modelos híbridos físico-estatísticos).
- Definição das métricas de avaliação (MAPE, RMSE, R², erro percentual energético).
- Estruturação de validação cruzada.
- Avaliação de interpretabilidade versus performance.
- Entregável de Valor: Relatório técnico comparativo com escolha justificada do modelo final e definição formal das métricas de performance.

## Etapa 5 - Teste de Modelos e Tuning de Algoritmos

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Maximizar precisão operacional e confiabilidade da solução antes da exposição à operação.

## Principais Atividades:

- Treinamento do modelo selecionado com dados históricos.
- Ajuste de hiperparâmetros para otimização de performance.
- Avaliação em diferentes regimes operacionais.
- Análise de estabilidade e sensibilidade do modelo.
- Entregável de Valor: Modelo preditivo calibrado com métricas consolidadas de desempenho e documentação técnica dos parâmetros utilizados.

## Etapa 6 - Implementação no Ambiente Ajinomoto

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Transformar o modelo desenvolvido em ferramenta operacional aplicável no dia a dia da planta.

## Principais Atividades:

- Estruturação do modelo em ambiente produtivo.
- Conexão com base de dados atualizada.
- Configuração de lógica de atualização periódica.
- Emissão de relatórios.
- Modelo preditivo implementado e operacional, conectado às bases internas e
- Entregável de Valor: pronto para uso contínuo.

## Etapa 7 - Análise de Resultados e Documentação de Insights

<!-- image -->

<!-- image -->

## Duração: 2* Semanas

Objetivo Estratégico: Converter o modelo em geração concreta de valor, traduzindo previsões em decisões operacionais.

## Principais Atividades:

- Identificação de ativos críticos e padrões de degradação.
- Consolidação de recomendações técnicas e estratégicas.
- Avaliação do desempenho do modelo em ambiente real.
- Documentação técnica e funcional do fluxo de dados, features e modelo para uso pelas áreas de negócio.
- Quantificação das oportunidades de redução de consumo energético.
- Validação conjunta dos resultados com as áreas envolvidas para ajustes finais com base no feedback do time.
- Entregável de Valor: Relatório executivo consolidando resultados, ganhos potenciais, recomendações de ação e roadmap de evolução analítica.

<!-- image -->

## Entrega Principal

<!-- image -->

## Modelo Preditivo de Eficiência e Consumo Energético

Desenvolvimento de modelo  estatístico/matemático capaz de estimar eficiência térmica esperada, consumo ótimo de vapor e probabilidade de degradação futura, com validação quantitativa (MAPE, RMSE) e documentação técnica das premissas, variáveis utilizadas e limites de aplicação.

<!-- image -->

## Requisições Necessárias

- Compliance: Acesso via ambiente virtual ou empréstimo de computadores .
- Acessos: Dados dos sensores e a conexão deles com o AWS.
- Dados: Tipos de sensores e quantidade.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 13 semanas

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 27/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Transformação da gestão térmica da planta de reativa para preditiva, com impacto direto em eficiência energética e previsibilidade operacional.

<!-- image -->

## AJINOMOTO

Duração

13 Semanas

2 Analistas e 1 validador

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

6x R$ 12.000,00

Total: 72.000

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