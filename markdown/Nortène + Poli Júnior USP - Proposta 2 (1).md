<!-- image -->

## Da planilha à plataforma: cálculos para geomembranas

Proposta de Parceria: Transformação das informações hoje estruturadas em Excel em uma plataforma digital para projetistas.

<!-- image -->

16 de janeiro, 2025

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Nortene é uma indústria B2B com forte atuação em proteção ambiental ,  fornecendo geossintéticos - com destaque  para  geomembranas  de  PEAD  -  aplicados  em  projetos  de  mineração,  aterros  e  outras  obras  que exigem impermeabilização e controle de resíduos. A empresa mantém relacionamento técnico com projetistas , instaladores, universidades e clientes finais, apoiando especificações e aplicações dos materiais.

Hoje,  os  cálculos  e  parâmetros  de  projeto  que  suportam  essas  aplicações  estão  concentrados  em planilhas Excel ,  onde  o  time  técnico consolida  premissas a  partir  de  literatura  e  experiência  prática.  Essas  planilhas reúnem  diferentes  verificações  e  parâmetros,  servindo  como  base  para orientar  especificações e  apoiar discussões técnicas - porém ainda de forma manual e dependente do uso direto do Excel .

<!-- image -->

<!-- image -->

doun!

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Sem uma ferramenta padronizada , muitos projetistas acabam adotando parâmetros 'genéricos' por prática de mercado, o que, muitas vezes não é executável na prática e pode gerar problemas na execução das obras. Além disso, o processo atual depende de consultas à literatura e do esforço de especialistas para levantar e aplicar cada parâmetro, podendo demandar cerca de duas horas-homem por parâmetro - e o projeto envolve diversos parâmetros, desde drenagem até impermeabilização.

No exemplo de um dimensionamento da vala de ancoragem, um cálculo inadequado pode comprometer a estabilidade  do  reservatório,  que  em  muitos  casos  é  classificado  como  barragem  e  monitorado  por risco  de ruptura , podendo gerar perdas financeiras e, dependendo do entorno, impactos mais graves .

## Porque isso é relevante:

- Segurança e conformidade em estruturas críticas: dimensionamentos inadequados (ex.: ancoragem) podem comprometer a estabilidade de reservatórios;
- Eficiência e padronização do processo de projeto: com vários parâmetros e esforço manual relevante por cálculo, a falta de padronização aumenta o tempo gasto e a variabilidade entre projetistas.

<!-- image -->

<!-- image -->

## A Resolução e o Novo Caminho

<!-- image -->

## Resolução:

Propomos  desenvolver  uma  plataforma  em Streamlit conectada  a  um motor  de  cálculo em  Python, transformando as regras e fórmulas hoje concentradas no Excel em um fluxo automatizado e padronizado. Na prática, o usuário insere os dados de entrada de projeto em uma interface guiada, o sistema valida os campos (unidades, faixas e obrigatoriedade), executa os cálculos conforme as premissas definidas e devolve os resultados com outputs padronizados e parâmetros dimensionados .

Com  isso,  a  Nortene  ganha agilidade no  processo  (menos  tempo  gasto  por  parâmetro), consistência  nos resultados (menos variabilidade entre projetistas) e redução de erros de entrada, além de criar uma ferramenta prática que facilita o dia a dia do ecossistema de projetistas e fortalece o relacionamento técnico com a marca.

## O que a Nortène poderia fazer com essa solução:

- Padronizar e acelerar o dimensionamento de projetos;
- Fortalecer o relacionamento com projetistas com uma ferramenta prática.

<!-- image -->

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

## Fase 1 - Imersão no contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo de como os processos da Nortène funcionam hoje de ponta a ponta.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Nortène;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados ;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Extração e entendimento das regras

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Garantir uma base técnica sólida e padronizada para o desenvolvimento do motor de cálculo, traduzindo as planilhas Excel em regras claras, rastreáveis e priorizadas.

## Principais Atividades:

- Coleta e organização das planilhas Excel existentes;
- Mapeamento de cada cálculo: inputs, outputs, premissas, unidades, limites e esboços do projeto;
- Levantamento de validações necessárias;
- Entregável de Valor: Entregar um backlog priorizado de cálculos/módulos e estrutura padrão do output

## Fase 3 - Desenvolvimento do script automatizado

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Implementar, em Python, um motor de cálculo que replique e padronize as fórmulas do Excel.

## Principais Atividades:

- Implementar funções em Python para cálculos;
- Criar validações automáticas (faixas aceitáveis, campos obrigatórios, etc)
- Implantar dependências entre parâmetros;
- Modelagem dos inputs/outputs (contrato do cálculo) e esboço final do projeto via ferramentas de Python;
- Entregável de Valor: Interface contendo os módulos de gestão de projetos, equipes e alocação, apontamentos por atividade e gestão de técnicos.

## Fase 4 - Construção da interface em Streamlift

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Disponibilizar o motor de cálculo em uma experiência prática e padronizada.

## Principais Atividades:

- Aplicação interativa em Streamlit , integrada à camada de dados e com acesso via web;
- Desenho do fluxo de uso (UX): definir a jornada do usuário por módulo de cálculo, além de inserir a etapa de concordar com os termos de uso ;
- Criação dos formulários de input : campos tipados (numérico/texto), unidades explícitas, máscaras e valores padrão quando aplicável;
- Exibição dos outputs : tabelas com parâmetros calculados, indicadores-chave e esboço do projeto;
- Entregável de Valor: Interface em Streamlit funcional integrada ao motor de cálculo, com inputs guiados e validados e visualização padronizada dos resultados.

## Fase 5 - Validação e Documentação Final

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras do sistema.

## Principais Atividades:

- Validação com a equipe da Nortène sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da Nortène;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Entregas Principais

<!-- image -->

<!-- image -->

## Automação do fluxo de dimensionamento

Entrega de um fluxo automatizado em que o usuário insere os dados de projeto uma única vez e o  sistema  executa  as  regras,  valida  os  inputs  e  devolve  os  parâmetros  dimensionados  e  a memória de cálculo de forma padronizada, reduzindo esforço manual e variabilidade.

## Plataforma para projetistas

Entrega  de  uma  aplicação  funcional  que  centraliza  os  cálculos  em  um  ambiente  único,  com formulários  estruturados,  validações  e  geração/exportação  dos  resultados,  permitindo  uso prático  pelo  ecossistema  de  projetistas  e  facilitando  a  escalabilidade  do  suporte  técnico  da Nortène.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 1 Consultor de Dados por 10 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Nortène:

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 23/01/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Redução do esforço manual e da variabilidade nos cálculos de projeto

<!-- image -->

## Entregas principais

- Plataforma interativa para projetistas
- Documentação para futuras manutenções

<!-- image -->

## Investimento

## 5x R$3.960,00

Total: R$19.800

Condição: Aprovação verbal até 13/02/2026 e assinatura do contrato até 23/02/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

- (34) 99811 - 4873

- Fernanda Guarato

fernanda.guarato@polijunior.com.br

(62) 99245-8622

Camila Santiago

camila.santiago@polijunior.com.br

<!-- image -->

<!-- image -->