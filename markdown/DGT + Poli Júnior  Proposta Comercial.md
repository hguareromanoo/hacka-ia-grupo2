<!-- image -->

## Painéis Integrados de Atendimento e Operação

Proposta de Parceria: Painéis em tempo real integrando SURI, DGT Care, Gestor RH e Zabbix para reduzir retrabalho no Excel e dar visibilidade contínua para equipe.

<!-- image -->

Dados &amp; IA por Poli Júnior

29 de janeiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente,  a  DGT  possui quatro  fontes principais  de  dados  e  sistemas  que suportam  a  operação e  o acompanhamento de indicadores: SURI (atendimento/WhatsApp), DGT Care (ocorrências e ordens de serviço), Zabbix (monitoramento de ativos) e Gestor RH (informações de pessoas). Apesar de os sistemas concentrarem dados  relevantes  -  com  APIs  disponíveis  e,  no  caso  do  DGT  Care,  uma  view  de  banco  já  obtida  -  essas informações  ainda não estão organizadas e apresentadas de  forma  realmente  utilizável  e  amigável  para acompanhamento  contínuo  e  tomada  de  decisão,  ficando  muito dependentes de extrações  pontuais e consultas dentro das próprias plataformas.

Do ponto de vista de infraestrutura, a empresa já conta com Oracle Cloud , onde está hospedado o ambiente de monitoramento, e que pode suportar iniciativas de centralização e disponibilização dessas informações.

<!-- image -->

junior

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje, apesar de existirem múltiplas fontes com dados valiosos (SURI, DGT Care, Zabbix e Gestor RH), a empresa enfrenta  uma baixa  visibilidade operacional  e  gerencial,  porque  as  informações  estão  dispersas  entre plataformas e, quando existem gráficos, eles são limitados e pouco amigáveis para acompanhamento recorrente. Na prática,  o  time  acaba  tendo  que  entrar  em  cada  sistema  para  consultar  indicadores,  e  quando  surge  uma demanda mais específica, recorre ao fluxo 'extrai → joga no Excel → analisa', gerando retrabalho , perda de tempo e baixa padronização .

Com isso,  fica  mais  difícil  monitorar  em  tempo  real,  cruzar  métricas  entre  sistemas  e  dar  transparência  para diretoria/CEO com uma visão consolidada e confiável do andamento da operação e dos atendimentos.

## Porque isso é relevante:

- Decisão lenta e pouca  visibilidade :  indicadores  ficam  espalhados  em  diferentes  sistemas,  com  visualizações limitadas, dificultando acompanhar a operação em tempo real;
- Retrabalho e baixa  padronização :  para  responder  demandas,  o  time  precisa  extrair  dados  e  analisar manualmente, o que consome tempo, aumenta erros e impede cruzar métricas entre plataformas.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A  Poli  Júnior  propõe  estruturar  uma  solução  de  dados  e  visualização  que  transforme  as  informações  hoje dispersas nos sistemas em uma visão consolidada e amigável .  Para isso, iremos conectar essas fontes via API, realizar tratamento e padronização dos  dados  e  disponibilizar dashboards no  Power  BI  com  atualização contínua.  As  visualizações  contemplarão  páginas  por  tema/sistema  e  uma  página  executiva  consolidada,  com possibilidade  de  publicação  e  acesso  em  ambiente  de  cloud  já  existente  na  empresa  (Oracle),  garantindo escalabilidade e acesso simples aos indicadores.

## O que a DGT poderia fazer com essa solução:

- Monitorar a operação  em  tempo  real  e  agir rápido :  acompanhar  atendimento,  ordens  de  serviço  e monitoramento em uma visão única, identificando gargalos, picos e desvios para correção imediata;
- Padronizar indicadores  e reduzir  retrabalho :  substituir  extrações  pontuais  e  análises  manuais  por  KPIs consistentes e atualizados automaticamente, aumentando confiabilidade e produtividade do time;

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

Imersão no Contexto ETAPA 1

<!-- image -->

Extração e conexão dos dados ETAPA 2

<!-- image -->

Desenvolvimento da dashboard e deploy na Oracle ETAPA 3

<!-- image -->

Documentação e Validação Final ETAPA 4

<!-- image -->

## Fase 1 - Entendimento do negócio e contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo do processo e das dinâmicas da DGT como um todo.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da DGT;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados e ao sistemas SURI, DGT Care, Zabbix e Gestor RH;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Extração e conexão dos dados

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Conectar e coletar os dados das plataformas, estruturando uma base confiável e atualizável para alimentar os dashboards.

## Principais Atividades:

- Mapeamento técnico das fontes: endpoints de API, autenticação, limites, campos disponíveis, etc;
- Desenvolvimento dos conectores e rotinas de extração : implementação das integrações e agendamento/execução recorrente na Oracle;
- Tratamento e padronização dos dados: limpeza, normalização de campos, deduplicação e criação de chaves para garantir consistência;
- Entregável de Valor: Uma camada de dados integrada e documentada, pronta para o Power BI.

## Fase 3 - Desenvolvimento da dashboard e deploy na Oracle

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Tornar o acompanhamento dos indicadores mais simples, visual e acessível, permitindo análises rápidas e comparativas.

## Principais Atividades:

- Construção de dashboard personalizado no Power BI, com cerca de 6 páginas, focado em uma página com uma visão consolidada e o restante das páginas para os sistemas mencionados;
- Estruturação de indicadores estratégicos ;
- Inserção de filtros para cruzamento de métricas e visualizações;
- Publicação da dashboard na Oracle, permitindo acesso via navegador por link com controle de permissões e atualização contínua;
- Entregável de Valor: Painel interativo que centraliza e apresenta os dados de maneira clara, com filtros e visualização dinâmica para suporte à tomada de decisão.

## Fase 4 - Validação e Documentação Final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da Dashboard para uso contínuo pela equipe da DGT.

## Principais Atividades:

- Validação com a equipe da DGT sobre a solução;
- Documentação do processo de construção da Dashboard;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Principais Objetivos

<!-- image -->

<!-- image -->

## Centralização e Padronização dos Dados Operacionais

Integrar e organizar os dados das plataformas, garantindo consistência, qualidade e padronização dos indicadores para que as informações deixem de estar dispersas e passem a ser confiáveis e utilizáveis no dia a dia.

## Visibilidade em Tempo Real para Operação e Liderança

Disponibilizar  dashboards  no  Power  BI  com  atualização  contínua  e  visões  por  área/sistema  e uma visão executiva consolidada, permitindo monitoramento recorrente dos principais KPIs e suporte direto à tomada de decisão rápida pela equipe e pela gestão.

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 1 Consultor de Dados por 10 semanas

- Graduando Engenheiro Politécnico da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + DGT :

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

A Chlorum Solutions operava sob uma constante ameaça de gargalos logísticos, pois quaisquer atrasos na gestão poderiam levar à paralisação total de sua produção. Essa complexidade se intensificava cada vez mais com a expansão de filiais pelo Brasil e América do Sul, de forma que suas ferramentas de monitoramento e controle em planilhas Excel se tornavam pouco eficazes e geravam altos custos operacionais.

## Solução

Desenvolvimento de dashboard que unificou e consolidou os principais indicadores das plantas de produção de cloro, permitindo o acompanhamento em tempo real do desempenho financeiro e operacional e evitando overflows nos tanques industriais.

<!-- image -->

## Impacto &amp; ROI

A partir do melhor modelo de visualização, permitimos à equipe da Chlorum que tomasse decisões mais ágeis e assertivas, reduzindo significativamente os custos operacionais. Além disso, fornecemos uma visão holística da empresa, que facilitou decisões estratégicas de melhoria da eficiência e sustentabilidade para a expansão da empresa.

<!-- image -->

## Cases de Sucesso

<!-- image -->

<!-- image -->

*Nomes e dados são falsos por questões de sigilo

<!-- image -->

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

## Cases de Sucesso

<!-- image -->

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 29/01/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Ganho de visibilidade contínua da operação, redução do retrabalho manual e aceleração de decisões para melhorar eficiência.

<!-- image -->

## Entregas principais

- Dados integrados e consolidados com dashboard associada;
- Documentação para futuras manutenções

Condição: Aprovação verbal até 19/02/2026 e assinatura do contrato até 01/03/2026

<!-- image -->

## Investimento

5x R$3.980,00

Total: R$19.900

## Condições Comerciais - Página extra

## Entregas principais

- Página extra com extração do Zabbix para cliente
- Documentação para futuras manutenções

Investimento

Adicional

<!-- image -->

5x R$4.780,00 2 semanas

Adicional de R$4.000

Total: R$23.900

Condição: Aprovação verbal até 25/02/2026 e assinatura do contrato até 05/03/2026

<!-- image -->

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenador de Negócios

Matheus Haug

matheus.haug@polijunior.com.br

(11) 99128-5784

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

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->