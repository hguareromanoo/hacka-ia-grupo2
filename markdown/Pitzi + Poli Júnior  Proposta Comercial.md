<!-- image -->

## Otimização da Precificação do Seguro via Modelo Preditivo

Proposta de Parceria: Desenvolver um modelo preditivo para reduzir distorções e estabilizar a estratégia de precificação ao longo do tempo, com governança e rastreabilidade.

<!-- image -->

itzi

Dados &amp; IA por Poli Júnior

23 de janeiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Pitzi atua hoje com proteção/seguro para celulares cobrindo roubo, furto, quebra, danos líquidos e oxidação. Como o preço do seguro é calculado como um percentual do valor do aparelho, estimar corretamente quanto vale cada modelo de celular é um ponto central para a precificação do seguro.

Atualmente,  a  empresa  utiliza  uma  tabela  interna  de  valores  baseada  em  uma regra  fixa de  depreciação, aplicada de forma constante/linear ao longo do tempo. Esse modelo funciona como uma referência padrão para precificar, mas não captura adequadamente as variações reais de depreciação entre marcas, configurações e ciclos  de  lançamento,  o  que  torna  a  avaliação  do  aparelho menos  precisa para  sustentar  a  precificação  do seguro.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

O modelo atual de depreciação da Pitzi é baseado em uma regra fixa, o que não acompanha como o preço dos celulares realmente  se  comporta no  mercado.  Na  prática,  a  depreciação  varia significativamente conforme marca, configuração (memória/armazenamento), categoria, eventos de lançamento, etc.

Com isso, a avaliação de valor pode ficar conservadora demais em alguns casos e agressiva demais em outros, gerando distorções no valor do aparelho e, consequentemente, na precificação do seguro .  Por  conta disso, a empresa está deixando alguns milhares de reais na mesa conforme comentado.

## Porque isso é relevante:

- Impacto financeiro direto: como o seguro é um percentual do valor do celular, distorções no valuation afetam margem e competitividade, podendo significar perda recorrente (deixando de capturar valor) ou preço fora do ótimo (perdendo vendas);
- Menos retrabalho e  decisões mais rápidas :  um  modelo  mais  aderente  reduz  validações  manuais  ,  padroniza critérios e acelera ajustes de pricing com mais confiança.

<!-- image -->

Fpitzi

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propôe desenvolver um modelo estatístico de depreciação de celulares, substituindo a regra fixa atual por uma abordagem orientada por dados .  A solução parte da base histórica adquirida para identificar os principais drivers de preço (ex.: marca, linha, memória/armazenamento, conectividade, especificações técnicas e efeitos de lançamento) e, a partir disso, calibrar curvas de depreciação mais realistas por segmentos.

Como  resultado,  a  Pitzi  passa  a  ter  uma  tabela  de  valores dinâmica  e  rastreável ,  com  premissas  claras  e atualizáveis, capaz de sustentar uma precificação de seguro mais precisa e consistente .

## O que a Pitzi poderia fazer com essa solução:

- Otimizar a precificação do seguro: definir valores do aparelho de forma mais precisa e padronizada, ajustando percentuais e regras com base em evidência; aumentando competitividade e reduzindo distorções de margem;
- Aprimorar  governança e tomada  de  decisão :  ter  visibilidade  dos  fatores  que  mais  influenciam  preço,  criar faixas/segmentações por perfil de aparelho e estabelecer um processo com menos retrabalho e mais controle.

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

Objetivo Estratégico: Entendimento profundo do processo atual e das necessidades do time da Pitzi.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Pitzi;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Estudo estatístico dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Compreender a base histórica e o comportamento de depreciação dos aparelhos, validando hipóteses do time e identificando os principais fatores que explicam a variação de preço.

## Principais Atividades:

- Análise de qualidade dos dados: tratamento de faltantes, padronização de categorias, detecção de inconsistências e outliers;
- Validação de hipóteses de negócio (ex.: impacto de lançamentos, diferença de depreciação por marca, efeito de memória/armazenamento);
- Análises exploratórias e estatísticas : distribuição de preços, correlações, segmentações por marca/linha/capacidade e comportamento temporal de depreciação;
- Entregável de Valor: Relatório de diagnóstico estatístico e base analítica preparada.

## Fase 3 - Tratamento e seleção de variáveis

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Estruturar um dataset final robusto para modelagem, garantindo consistência dos dados e selecionando as variáveis que mais explicam o valor e a depreciação dos aparelhos.

## Principais Atividades:

- Padronização e enriquecimento das variáveis: normalização de categorias e criação de campos derivados;
- Codificação e preparação para ML: encoding de variáveis categóricas, escalonamento quando aplicável e definição da granularidade correta do registro (modelo/mês);
- Definição do dataset final e critérios de validação: divisão treino/teste e definição de métricas para avaliação do desempenho;
- Entregável de Valor: Dataset final para modelagem e documento consolidando as features.

## Fase 4 - Confecção do modelo

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Desenvolver um modelo preditivo capaz de estimar o valor do aparelho e sua depreciação ao longo do tempo.

## Principais Atividades:

- Teste de diferente modelos de Machine Learning para testar o desempenho;
- Calibração e ajuste fino : tuning de hiperparâmetros, tratamento de vieses e refinamento para reduzir erro e aumentar estabilidade das previsões;
- Geração das curvas de depreciação: consolidação das previsões em curvas/parametrizações utilizáveis;
- Entregável de Valor: Modelo preditivo validado e curvas de depreciação calibradas.

## Fase 5 - Deploy do modelo (opcional)

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Disponibilizar o modelo em um formato utilizável pelo time da Pitzi.

## Principais Atividades:

- Definição da cloud que será realizado o deploy;
- Versionamento do modelo e parâmetros de configuração;
- Definição da interface e formato de uso do modelo;
- Entregável de Valor: Modelo preditivo rodando no sistema interno.

## Fase 6 - Validação e documentação final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras do modelo

## Principais Atividades:

- Validação com a equipe da Pitzi sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da equipe;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções.

## Principais Objetivos

<!-- image -->

<!-- image -->

## Valor de depreciação mais preciso

Construir um modelo estatístico para estimar o valor do aparelho e sua depreciação ao longo do tempo, substituindo a regra fixa/linear por curvas mais aderentes à realidade por marca, modelo e configuração.

## Precificação do seguro mais eficiente e consistente

Aprimorar a precificação do seguro ao usar um valuation mais confiável, reduzindo distorções (conservador/agressivo), diminuindo perdas financeiras recorrentes e aumentando a consistência das decisões do time de pricing.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 9 ou 11 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Pitzi:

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 23/01/2025; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais - com deploy

<!-- image -->

## itzi

## Entregas principais

- Modelo preditivo  de depreciação
- Documentação para futuras manutenções

<!-- image -->

## Investimento

5x R$8.760,00

Total: R$43.800

Condição: Aprovação verbal até 13/02/2026 e assinatura do contrato até 23/02/2026

## Impacto

mais precisa conversão margem

## Condições Comerciais - sem deploy

<!-- image -->

## itzi

## Entregas principais

- Modelo preditivo  de depreciação
- Documentação para futuras manutenções

<!-- image -->

## Investimento

5x R$7.180,00 Total: R$35.900

Condição: Aprovação verbal até 13/02/2026 e assinatura do contrato até 23/02/2026

## Impacto

mais precisa conversão margem

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Representante de vendas

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

## Próximos Passos:

- Aprovação Verbal até data estipulada
- Coleta de informações por meio do formulário
- Validação jurídica da minuta contratual
- Assinatura do contrato pelos representantes

<!-- image -->