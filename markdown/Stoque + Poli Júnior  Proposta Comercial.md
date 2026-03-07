<!-- image -->

## Estruturação do Processo de Fechamento Financeiro

Proposta de Parceria: Padronização de rotinas e integração das bases atuais para reduzir retrabalho, aumentar confiabilidade dos números e apoiar a tomada de decisão da diretoria.

<!-- image -->

Dados &amp; IA por Poli Júnior

3 de fevereiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente, o financeiro da Stoque - o coração da empresa - opera com informações descentralizadas e pouco padronizadas : existem múltiplas planilhas e templates circulando entre áreas, com versões diferentes e dados que não se conectam de forma consistente. Esse cenário faz com que o fechamento mensal dependa de um esforço concentrado nos primeiros dias do mês, marcado por retrabalho , validações sucessivas e correções de inconsistências até que os números coincidam.

Como consequência, os relatórios para diretoria acabam sendo montados manualmente - frequentemente a partir  de  Excel,  com  geração  de  gráficos  e  consolidação  em  apresentações  -  e  os  resultados  nem  sempre retornam  de forma  estruturada para  as  áreas  responsáveis,  reduzindo  a previsibilidade e  a  capacidade  de acompanhamento ao longo do mês.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje, o fechamento financeiro se transforma em um esforço concentrado e desgastante porque as informações necessárias  estão  distribuídas  em  múltiplas  planilhas  e  nem  sempre  padronizadas.  Como  consequência,  uma parte  relevante  do tempo do  time  é consumida por conferências , correções e retrabalho para  'fazer  os números  baterem',  e  os  materiais  de report acabam  sendo  montados manualmente .  Esse  modelo dificulta construir o resultado ao  longo  do  mês, aumenta o risco de atrasos e inconsistências e  impede que o time chegue ao final do ciclo com um processo pré-pronto, no qual bastaria executar poucos passos para consolidar, reportar e direcionar encaminhamentos para a diretoria.

## Porque isso é relevante:

- Tomada de decisão da diretoria fica vulnerável :  quando os números chegam tarde e com divergências entre planilhas, aumenta o risco de a liderança decidir com base em informações inconsistentes;
- Custo  oculto  de  retrabalho e baixa  previsibilidade :  se  consome  horas  do  time  financeiro  em  conferência  e correção, reduzindo produtividade e impedindo o acompanhamento contínuo ao longo do mês.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli  Júnior  propõe estruturar  e  padronizar o  processo  de fechamento  financeiro ,  consolidando  as informações hoje dispersas em um fluxo único e consistente . Isso inclui definir regras de lançamento, organizar as  fontes  e  responsabilidades  por  etapa  e  automatizar  a  consolidação  recorrente.  Como  propósito  central,  a Stoque  passa  a  realizar  o  fechamento  e  gerar  os  reportes  de  forma  muito  mais simples e rápida :  em  vez  de montar relatórios manualmente e refazer validações em planilhas, a equipe consegue extrair os encaminhamentos com poucos passos e consolidar tudo num painel interativo , reduzindo significativamente o trabalho operacional e aumentando a confiabilidade das informações para a diretoria.

## O que a Stoque poderia fazer com essa solução:

- Gerar reportes executivos de forma automática e padronizada :  ao  final  do mês, a Stoque consegue produzir rapidamente os materiais de diretoria a partir de uma base consolidada, evitando processos manuais;
- Acelerar o fechamento e facilitar encaminhamentos : com a consolidação acontecendo ao longo do mês, o time passa a chegar no período de fechamento apenas para validações finais e leitura gerencial.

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

Objetivo Estratégico: Entendimento profundo de como o financeiro da Stoque funciona hoje de ponta a ponta.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Stoque;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados e ao ERP Sankhya;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Scripts de extração do ERP

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Automatizar a extração padronizada dos dados do ERP (Sankhya), garantindo cargas recorrentes, rastreáveis e consistentes.

## Principais Atividades:

- Mapeamento técnico das fontes no ERP: identificar relatórios/tabelas necessárias (ex.: lançamentos, contas, centros de custo, calendário) e seus filtros (período/competência, unidade, status);
- Definição do método de extração : via exportação padrão do ERP, consulta/ODBC, API ou rotina de relatórios agendados;
- Desenvolvimento do script de extração : parametrização por período, padronizações, tratamento de erros e controle de duplicidade por chave;
- Entregável de Valor: Pipeline de extração do ERP operacional (script executável e documentado) gerando arquivos padronizados para uso nas próximas etapas.

## Fase 3 - Implementar regras de negócio

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Transformar os dados extraídos do ERP (brutos) em uma base confiável e padronizada, aplicando regras de negócio, ajustes e traduções necessárias.

## Principais Atividades:

- Levantamento e parametrização das regras em tabelas de configuração;
- Implementação em script (Python/ETL) para aplicar automaticamente as regras sobre os dados do ERP, gerando a camada final pronta para consumo;
- Validação e conciliação com checagens automáticas;
- Base gerencial consolidada com regras de negócio aplicadas e documentação
- Entregável de Valor: das regras para sustentação e evolução.

## Fase 4 - Desenvolvimento da dashboard

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Construir um dashboard gerencial no Microsoft Power BI, permitindo acompanhamento contínuo e geração de reportes do fechamento com poucos passos.

## Principais Atividades:

- Modelagem para BI : definir medidas e regras em DAX (ex.: realizado vs orçamento, variações, tendências), hierarquias e filtros;
- Construção das páginas e visuais da Dashboard: visão executiva (KPIs), budget vs realizado, resultados, principais desvios,  rateio (timesheet × custo) e análises por recorte;
- Configurar refresh, permissões/acessos e testar performance e consistência;
- Entregável de Valor: Dashboard utilizável pelo financeiro.

## Fase 5 - Validação e Documentação Final

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da ferramenta para uso contínuo pela equipe da Stoque.

## Principais Atividades:

- Validação com a equipe da Stoque sobre a solução;
- Documentação do processo de construção do script de automação e da Dashboard;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções.

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Padronizar e automatizar o fluxo de fechamento financeiro

Integrar os dados do ERP e as informações hoje tratadas em planilhas em um processo único e recorrente,  reduzindo  retrabalho,  inconsistências  e  tempo  de  fechamento,  com  validações  e rastreabilidade para garantir confiabilidade dos números.

## Viabilizar reportes e direcionamentos executivos com poucos passos

entregar  uma  base  consolidada  e  um  dashboard  no  Power  BI  que  permita  acompanhar resultado,  caixa,  orçamento  vs  realizado  e  desvios  ao  longo  do  mês,  gerando  materiais  de diretoria e encaminhamentos de forma padronizada, sem depender de montagem manual em Excel/PPT.

## Equipe Dedicada ao Projeto do Agente e Parceria

## 1 Consultor de Dados por 10 semanas

- Graduando Engenheiro Politécnico da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Stoque :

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 03/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Transformar o fechamento financeiro de um processo manual e reativo em uma rotina contínua, padronizada e automatizada

<!-- image -->

## Investimento

5x R$4.340,00

Total: R$21.700

<!-- image -->

## Entregas principais

- Dashboard com toda a consolidação do financeiro
- Documentação para futuras manutenções

Condição: Aprovação verbal até 23/02/2026 e assinatura do contrato até 03/03/2026

<!-- image -->

## Estruturação de People Analytics para o RH: Monitoramento Contínuo de Clima

Proposta de Parceria: Implantação de um processo estruturado de coleta e organização de dados, com painéis gerenciais para direcionar iniciativas de engajamento e retenção de talentos.

<!-- image -->

Dados &amp; IA por Poli Júnior

3 de fevereiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A  Stoque  tem  como prioridade  estratégica acompanhar  a satisfação  do  colaborador (eNPS),  indicador diretamente relacionado à retenção de talentos e ao turnover .  Hoje, o RH já possui uma iniciativa de medição de  clima,  porém  com baixa  frequência (em  geral,  duas  vezes  ao  ano  -  março  e  dezembro),  o  que  gera  um intervalo longo sem  visibilidade sobre mudanças no engajamento, especialmente em  períodos  de transformações internas e externas. Na prática, isso faz com que o RH tenha menos capacidade de 'antecipar' movimentos e reações do time, atuando muitas vezes de forma reativa .

Além disso, a medição atual tende a se concentrar em um resultado agregado ('um número final'), com pouca profundidade para  explicar  o  que  está  por  trás  do  indicador  e  orientar  decisões:  quais  fatores  influenciam  o eNPS, quais temas estão mais críticos e quais grupos demandam atenção prioritária. Em paralelo, o RH já vem evoluindo na automação e organização de processos operacionais, o que cria uma base positiva para avançar para  uma  camada  de People  Analytics  mais  estruturada ,  com  dados  integrados  e  direcionamento  claro  de ações.

<!-- image -->

junior

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Apesar de a satisfação do colaborador (eNPS) ser uma prioridade estratégica, o RH tem pouca capacidade de gestão contínua do clima por conta da baixa frequência de medição e da baixa explicabilidade dos resultados. Na prática, isso cria 'zonas cegas' longas :  mudanças externas do mercado e decisões internas podem afetar a percepção dos colaboradores por semanas ou meses sem que o RH consiga capturar o impacto em tempo hábil. Quando o resultado chega, ele aparece sem detalhamento consistente dos fatores causais, sem segmentação e sem  priorização  clara  do  que  atacar  primeiro.  Isso  aumenta  o risco de atuar  de  forma  reativa ,  com  ações genéricas, e de perder talentos por motivos que poderiam ter sido percebidos e tratados com antecedência .

## Porque isso é relevante:

- Antecipação de riscos e retenção de talentos : sem acompanhamento contínuo, a empresa descobre problemas tarde demais, quando já viraram queda de engajamento, aumento de turnover e perda de pessoas-chave.
- Eficiência e foco em ações de maior impacto : ao invés de iniciativas amplas e pouco direcionadas, entender os fatores que movem o eNPS permite priorizar ações com maior retorno (por tema, time, perfil e período).

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A proposta da Poli Júnior é criar um processo contínuo e acionável de monitoramento do clima organizacional. Para  isso,  implementaremos  um modelo de coleta recorrente  de  dados  de satisfação e  a consolidação  das bases já  existentes do RH (pesquisas atuais, indicadores de turnover e dados operacionais disponíveis). A partir dessa base estruturada, desenvolveremos uma camada analítica que torne o eNPS 'explicável', identificando os principais fatores que influenciam o indicador, recortes relevantes e tendências. Por fim, entregaremos painéis e uma  rotina  de  acompanhamento  para  orientar  decisões  e  priorizar  ações  do  RH  e  da  liderança,  permitindo antecipar riscos , direcionar iniciativas e sustentar melhorias de engajamento e retenção.

## O que a Stoque poderia fazer com essa solução:

- Gestão  ativa do  clima  ao  longo  do  ano:  acompanhar  o  'pulso'  do  colaborador  em  ciclos  curtos  e  reagir rapidamente a mudanças internas e externas, com ações preventivas antes que o problema se consolide.
- Tomada de decisão orientada  por dados no RH: transformar o eNPS em um indicador 'explicável' (drivers + recortes) para priorizar iniciativas de maior impacto e medir o efeito real de cada ação.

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

Objetivo Estratégico: Entendimento profundo de como o processos do RH funcionam hoje dentro da Stoque.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Stoque;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados ;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Criação do formulário de coleta

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Definir e implementar um formulário de coleta recorrente que capture o eNPS e seus principais drivers de forma consistente e comparável ao longo do tempo

## Principais Atividades:

- Desenho do questionário : eNPS, perguntas de drivers (temas prioritários), campos mínimos de segmentação e com regras de anonimização;
- Definição da cadência e do processo : frequência (mensal/quinzenal), janela de resposta, comunicação padrão e responsáveis pelo disparo/controle;
- Implementação e testes : construção do formulário na ferramenta escolhida;
- Entregável de Valor: Formulário de clima pronto para uso, com questionário padronizado, segmentações definidas e processo de aplicação estabelecido para coleta recorrente.

## Fase 3 - Extração e consolidação dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Extrair e consolidar, de forma automatizada e padronizada, os dados do sistema corporativo de RH para criar uma base única e confiável que complemente o formulário.

## Principais Atividades:

- Mapeamento técnico das tabelas necessárias (cadastro, movimentações, desligamentos, datas-chave, área/time, tempo de casa) e definição do método de extração;
- Desenvolvimento do pipeline de extração e consolidação (script em Python/ETL) com padronização de colunas, tratamento de tipos e deduplicação;
- Validação e governança : checagens de qualidade e aplicação de regras para consumo analítico;
- Entregável de Valor: Base consolidada pronta para análise com rotina automatizada de atualização e validações registradas.

## Fase 4 - Integração dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Integrar os dados do formulário com a base do RH, criando uma camada analítica única e governada que permita cruzamentos por recortes e leitura de tendências.

## Principais Atividades:

- Definir modelo de integração (ex.: período/competência, área/time, etc);
- Implementar a integração via pipeline (Python/ETL) e normalizar dimensões;
- Validar consistência e gerar camada 'Gold': checagens de integridade e documentação do modelo para consumo no BI;
- Entregável de Valor: Camada analítica integrada com recortes padronizados e regras de anonimização aplicadas para viabilizar análises e dashboards.

## Fase 5 - Desenvolvimento da dashboard

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Disponibilizar um dashboard gerencial que torne o eNPS/clima 'explicável' e permita acompanhar evolução, identificar alertas e priorizar ações de engajamento e retenção.

## Principais Atividades:

- Modelagem para BI: definir medidas, indicadores e recortes (área/time, tempo de casa etc.);
- Desenvolvimento do painel : construir por volta de 5 páginas (visão executiva, drivers e prioridades, recortes, evolução temporal) com navegação clara e leitura para liderança;
- Realizar rotina de atualização : configurar refresh, acessos e permissões, validação dos números e um guia de uso/ritual para acompanhamento recorrente;
- Entregável de Valor: Dashboard conectado à base integrada, com métricas validadas, recortes anonimizados e atualização configurada para acompanhamento contínuo do clima.

## Fase 6 - Validação e Documentação Final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da ferramenta para uso contínuo pela equipe da Stoque.

## Principais Atividades:

- Validação com a equipe da Stoque sobre a solução;
- Documentação do processo de construção dos scripts de extração, coleta e construção da Dashboard;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Estruturar um monitoramento contínuo e confiável de clima/eNPS

Implementar coleta recorrente e consolidar as informações para sair do modelo semestral e dar visibilidade ao longo do ano. Com isso, o RH passa a acompanhar variações em tempo hábil e medir o efeito de mudanças internas e externas antes do próximo ciclo formal.

## Transformar o eNPS em direcionamento prático para ação

Identificar drivers e recortes (por tema, área, perfil e período) e entregar uma visão gerencial que priorize iniciativas de engajamento e retenção com base em evidências. Além do indicador, a solução aponta causas prováveis, sugere prioridades e viabiliza  um  acompanhamento consistente de evolução e resultados das ações.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 1 Consultor de Dados por 12 semanas

- Graduando Engenheiro Politécnico da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Stoque :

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 03/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Dar ao RH visibilidade contínua e acionável sobre o clima (eNPS)

<!-- image -->

## Entregas principais

- Sistema de People Analytics para clima
- Documentação para futuras manutenções

<!-- image -->

## Investimento

5x R$5.200,00

Total: R$26.000

Condição: Aprovação verbal até 23/02/2026 e assinatura do contrato até 03/03/2026

## Condições Comerciais para as duas propostas

<!-- image -->

Investimento

7x R$6.814,28

Total: R$47.700

## Impacto

Mais previsibilidade e qualidade na de decisão no Financeiro e no RH

<!-- image -->

7x R$6.337,14 7%

Total: R$44.360

Condição: Aprovação verbal até 23/02/2026 e assinatura do contrato até 03/03/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenadora de Negócios

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

Consultor de negócios

Theo Marcello

theo.marcello@polijunior.com.br

(11) 99526-2125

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