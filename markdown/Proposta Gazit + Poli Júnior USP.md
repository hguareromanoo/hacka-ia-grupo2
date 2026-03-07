<!-- image -->

## Automação Inteligente do Processo de Contas a Pagar da Gazit

Proposta de Parceria: Projeto de diagnóstico, redesenho e automação do processo de Compras + Contas a Pagar, com foco inicial em um case piloto, incluindo identificação de oportunidades, desenho da solução, desenvolvimento das automações e implantação integrada ao SAP e ao fluxo operacional existente.

<!-- image -->

<!-- image -->

o0

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente, a Gazit possui uma área estruturada de Processos e Projetos, com mapeamentos já realizados em departamentos-chave como Contábil/Fiscal e Financeiro. Esses processos estão bem documentados,  com  fluxogramas  claros,  políticas  definidas  e  utilização  intensiva  do  SAP  como sistema central de operação, além de apoio de terceiros (contabilidade/fiscal).

Apesar  desse  nível  de  maturidade  em  mapeamento,  o  processo  de  Compras  +  Contas  a  Pagar permanece altamente manual na execução diária. Atividades como conferência de documentos, validação  de  contratos,  leitura  de  notas  fiscais  em  PDF,  checagem  de  aderência  à  política  e liberação para pagamento exigem análise humana processo a processo, todos os dias, para uma volumetria mensal média entre 1.200 e 1.500 notas fiscais.

<!-- image -->

X

<!-- image -->

oun!

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

Mesmo com processos bem definidos, a execução manual gera gargalos relevantes que impactam diretamente eficiência, risco e capacidade analítica do time.

## Principais problemas identificados:

- Alto  esforço  operacional  diário  para  conferência  manual  de  PDFs,  contratos,  mapas  de  cotação  e  notas fiscais, consumindo tempo de profissionais seniores
- Risco operacional e de compliance, dado que validações críticas dependem exclusivamente de conferência humana
- Baixa escalabilidade do modelo atual, que cresce linearmente com volume de documentos e fornecedores

## Por que é relevante atuar agora:

- O processo é recorrente, diário e de alta volumetria, o que potencializa ganhos com automação
- Há políticas claras e regras objetivas que favorecem automação baseada em regras e IA
- A  ausência  de  automação  limita  o  time  de  atuar  em  atividades  estratégicas  (fluxo  de  caixa,  análises financeiras, melhoria contínua)

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A proposta consiste em evoluir o processo de Contas a Pagar da Gazit de um modelo manualvalidado para um modelo automatizado e assistido por IA, mantendo governança, rastreabilidade e aderência total às políticas internas.

A solução combina Gestão de Processos, Automação e Inteligência Artificial, atuando diretamente  nos  pontos  de  maior  esforço  operacional:  leitura  de  documentos,  validações obrigatórias, checagens de conformidade e pré-análise para aprovação. O objetivo não é eliminar o  controle  humano,  mas  reduzir  drasticamente  o  trabalho  manual,  direcionando  o  time  para análise de exceções e decisões de maior valor.

Além  da  identificação  das  oportunidades,  a  proposta  contempla  implementação  técnica completa, considerando que a Gazit não possui hoje uma equipe dedicada de automação/IA.

<!-- image -->

+

<!-- image -->

## Agenda

## Nossa Abordagem Proposta Nossa Abordagem Proposta

Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Nossa Abordagem Proposta - Frente de Dados&amp;IA

<!-- image -->

Imersão no Contexto (1) ETAPA 1

<!-- image -->

Embeddings e Indexação Vetorial (2) ETAPA 5

<!-- image -->

Estruturação dos dados (2) ETAPA 3

<!-- image -->

Entendimento das Regras de Contas a Pagar (1) ETAPA 2

<!-- image -->

Confecção do agente (2) ETAPA 6

<!-- image -->

+

<!-- image -->

<!-- image -->

OCR (Extração dos PDFs) (3) ETAPA 4

Interface para acesso da IA (2) ETAPA 7

<!-- image -->

Orquestração (2) ETAPA 8

<!-- image -->

Documentação e Validação Final (1) ETAPA 9

<!-- image -->

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir que a solução seja desenhada de forma aderente à realidade operacional, regulatória e técnica da Gazit, reduzindo riscos de retrabalho e garantindo aderência às normas desde o início.

## Principais Atividades:

- Levantamento do cenário atual da Gazit, incluindo modelo de negócio, público-alvo (operadoras), fluxo operacional vigente e objetivos de médio e longo prazo da plataforma.
- Mapeamento das regras de negócio e recebimento de arquivos input como exemplo .
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Análise do processo atual de validação e correção de dados regulatórios , identificando gargalos operacionais , riscos e pontos críticos de dependência manual.
- Alinhamento conceitual sobre o papel da ferramenta (camada de qualificação de dados) e sobre o escopo do Módulo 1 dentro da visão futura da plataforma.
- Entregável de Valor: Documento de imersão e alinhamento de escopo, consolidando contexto, objetivos, limitações e premissas do projeto.

## Etapa 2 - Entendimento das Regras de Contas a Pagar

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Converter o conhecimento operacional em uma 'lógica de controle' que a automação e a IA possam executar de forma consistente.

## Principais Atividades:

- Tradução da política/cartilha em regras objetivas: 'documentos obrigatórios', vigência, coerência entre NF/contrato/pedido/mapas.
- Definição de critérios de 'aprovável / pendência / bloqueio' e severidade de inconsistência.
- Testes técnicos com bases reais ou simuladas para garantir desempenho, precisão e aderência às regras regulatórias mapeadas.
- Entregável de Valor: Validação de todo entendimento das regras do setor

## Etapa 3 - Estruturação dos dados

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Criar uma base confiável e estruturada para alimentar automações, OCR e IA, reduzindo ruído e retrabalho técnico.

## Principais Atividades:

- Levantamento das fontes : SAP (campos do processo), pastas/repositórios de PDFs e eventuais registros de cancelamento.
- Definição do modelo de dados do projeto (tabelas/entidades: pedido, NF, contrato, fornecedor, shopping, aprovações, status).
- Construção do pipeline inicial de coleta e padronização (nomenclatura, tipos, datas, CNPJ, valores, chaves do pedido).
- Entregável de Valor: Base estruturada e preparação para o OCR.

## Etapa 4 - OCR (extração dos pdfs)

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Transformar o conteúdo não estruturado (PDF) em dados utilizáveis para validação automática e IA.

## Principais Atividades:

- Padronização do processamento de PDFs e classificação automática por tipo de documento.
- Implementação de OCR/extração de texto + extração de campos-chave (datas, valores, CNPJ, vigência, número do pedido, itens relevantes).
- Validação amostral com time (comparando extração vs. documento original) e ajustes finos .
- Entregável de Valor: Pipeline de OCR e ajuste fino da extração.

## Etapa 5 - Embeddings e Indexação Vetorial

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Permitir que o agente de IA encontre rapidamente evidências nos documentos e explique decisões com base no conteúdo.

## Principais Atividades:

- Preparação do conteúdo para busca semântica (chunking inteligente por tipo de documento: cláusulas de contrato, cabeçalho de NF, etc.).
- Geração de embeddings e criação do índice vetorial para consulta rápida e contextual.
- Definição de metadados obrigatórios (shopping, fornecedor, data, pedido SAP, tipo documento, versão) para filtros e rastreabilidade.
- Entregável de Valor: Preparação do ambiente vetorizado para utilização da IA

## Etapa 6 - Confecção do agente

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Substituir a leitura manual por uma análise automática confiável, explicável e auditável.

## Principais Atividades:

- Criação do agente de IA com 'tools' conectadas: consulta ao índice vetorial, consulta a dados estruturados (SAP), leitura do OCR e execução de regras.
- Implementação do raciocínio orientado a evidências : o agente sempre retorna análises + trechos do documento (onde encontrou).
- Desenvolvimento de saídas padronizadas: status, inconsistências, documentos faltantes, recomendação de ação e resumo do caso.
- Entregável de Valor: Agente IA com respostas padronizadas e organizadas

## Etapa 7 - Interface e Dashboard para acesso da IA

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Garantir adoção: transformar a IA em uma ferramenta operacional simples, que acelera o dia a dia e mantém governança.

## Principais Atividades:

- Construção da interface (web) para fila de processos: filtros por shopping, vencimento, fornecedor, status e prioridade.
- Tela de detalhe com: checklist automático, status 'aprovável/pendência/bloqueio', justificativas e visualização do PDF com destaques.
- Ações operacionais: aprovar, devolver, marcar para revisão, comentar e registrar evidências para auditoria.
- Entregável de Valor: Script de automação funcional, validado tecnicamente e pronto para integração com interface de usuário.

## Etapa 8 - Desenvolvimento do Script de Orquestração

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Operacionalizar a solução em produção com estabilidade, escalabilidade e previsibilidade (sem depender de operação manual).

## Principais Atividades:

- Implementação do orquestrador do fluxo ponta a ponta: captura → OCR → indexação → execução do agente → atualização de status/saídas.
- Rotinas diárias e por evento (ex.: novo PDF anexado, novo processo, vencimento próximo).
- Mecanismos de monitoramento: logs, alertas, reprocessamento, filas e controle de falhas.
- Integração com o fluxo de devolução: criação de 'pendências' e mensagens padronizadas para correção.
- Entregável de Valor: Interface funcional integrada ao motor de validação, pronta para uso operacional.

## Etapa 9 - Validação e Documentação Final

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Garantir confiabilidade, clareza de uso e segurança operacional antes da disponibilização da ferramenta.

## Principais Atividades:

- Documentação técnica e funcional da solução, incluindo regras implementadas, fluxos de uso e orientações para operação e manutenção.
- Validação conjunta com a Gazit, testando cenários reais de uso e ajustando comportamento da ferramenta conforme feedback .
- Preparação da solução para entrada em produção e uso inicial.
- Solução validada em ambiente final, acompanhada de documentação completa
- Entregável de Valor: e aprovada para uso comercial.

## Entregas Principais

<!-- image -->

## Automação e Orquestração do Contas a Pagar

Implementação de um 'motor' de automação que operacionaliza o fluxo de contas a pagar de ponta a ponta, reduzindo o trabalho manual repetitivo e padronizando a execução diária. Essa entrega contempla a integração com o SAP, a aplicação automática das regras da política. O resultado é um processo mais rápido, consistente e escalável, diminuindo cliques, retrabalho e tempo gasto com atividades mecânicas.

## Agente de IA para Leitura e Validação dos PDFs

Desenvolvimento  de  um  agente  de  IA  capaz  de  interpretar  cerca  de  1.500  PDFs  mensais, substituindo a leitura manual por uma análise orientada a evidências. A entrega inclui o pipeline de  OCR  e  extração  de  conteúdo,  a  indexação  vetorial  para  busca  semântica  e  o  agente  com ferramentas para cruzar o que está nos documentos com os dados do processo. Na prática, o time  passa  a  focar  em  exceções  e  casos  críticos,  mantendo  compliance  e  elevando  a confiabilidade da conferência.

<!-- image -->

<!-- image -->

<!-- image -->

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto e Parceria

## 2 Consultores de Dados por 16 semanas

- Graduando Engenheiro Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Gazit:

- Serão realizados reports semanais de pelo menos 30 minutos entre os stakeholders e a equipe para colaboração com os insumos necessários para o projeto e alinhamento de entregáveis da Poli Júnior.
- O projeto será iniciado mediante acesso aos dados e logins necessários para sua execução.
- Com viabilidade de tempo e percurso, visitas presenciais enriquecem a relação.
- Serão realizadas coletas de satisfação no decorrer da execução e após sua implementação.
- A Poli Júnior se propõe a realizar termos aditivos para contratação de serviços adicionais.

<!-- image -->

+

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

## Brasif

## Problema

A equipe da Brasif estava sobrecarregada com um processo manual de extração de dados de documentos fiscais, uma tarefa lenta, repetitiva e suscetível a erros.

## Solução

Desenvolvemos uma solução de automação inteligente, criando um script em Python integrado a um modelo de IA (Llama 4 Scout). O sistema foi arquitetado em quatro camadas lógicas para identificar fornecedores, classificar tipos de documento e extrair dados de forma autônoma, incluindo um mecanismo de fallback para PDFs baseados em imagem.

<!-- image -->

## Impacto &amp; ROI

A implementação do projeto equipou a empresa com uma nova capacidade estratégica. A eliminação completa das tarefas manuais de extração de dados para os documentos processados, liberando a equipe para atividades de maior valor analítico e garantindo a confiabilidade do processo automatizado.

## Cases de Sucesso

<!-- image -->

## V.tal

Economizando Mais de 4800 Horas Anuais com um Agente Copiloto de IA Generativa

## Problema

A V.taloperava com painéis e automações internas dispersas, gerando ineficiência e uma crescente preocupação na alta gestão. Essa fragmentação não apenas limitava a produtividade, mas também criava uma séria vulnerabilidade de segurança, com dados sigilosos sendo expostos em chatbots públicos, causando preocupação sobre a governança e o risco cibernético.

## Solução

Para unificara inteligência e garantir a governança, foi desenvolvido um agente copiloto de IA generativa customizado. Utilizando o Gemini na GCP, a solução foi integrada à nuvem da V.tal através de uma nova interface em Power Apps, capacitando a alta gestão com funcionalidades de análise inteligente de documentos, geração de conteúdo e outras tarefas estratégicas em um ambiente seguro.

<!-- image -->

## Impacto &amp; ROI

A solução centralizada otimizou o tempo de  mais  de  200  funcionários  da  alta gestão e 3.000 funcionários das equipes, impulsionando a estratégia.

- Economia de mais de 4.800 horas anuais , convertendo-se em mais de R$585.000 anualmente em recursos estratégicos
- Fortalecimento da cibersegurança ao eliminar o uso de ferramentas externas e posicionamento da V.tal à frente no mercado de IA.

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 12/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

## Antes de terminarmos...

<!-- image -->

<!-- image -->

## Condições Comerciais - Automação

<!-- image -->

<!-- image -->

Duração

8 Semanas

2 Analistas e 1 Validador

## Impacto

Automação das etapas padronizadas envolvidas no processo de contas a pagar

<!-- image -->

<!-- image -->

Investimento

5x R$7.000,00

Total: R$35.000

## Condições Comerciais - IA para Interpretação de PDFs

<!-- image -->

<!-- image -->

8 Semanas

2 Analistas e 1 Validador

## Impacto

Aumento na assertividade e redução do retrabalho na interpretação de PDFs instantaneamente via IA

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

5x R$8.000,00

Total: R$40.000

## Condições Comerciais - Dashboard e interface

<!-- image -->

<!-- image -->

2 Semanas 2 Analistas e 1 Validador

## Impacto

Desenvolvimento de dashboard para acompanhamento de métricas e performance em tempo real e interface de uso do agente

<!-- image -->

<!-- image -->

Investimento

2x R$7.500,00

Total: R$15.000

## Condições Comerciais - Pacote Completo sem Dashboard

<!-- image -->

<!-- image -->

Duração

16 Semanas

2 Analistas e 1 Validador

## Impacto

Redução significativa do esforço manual diário no Contas a Pagar, com mais controle, menos risco e maior foco estratégico do time financeiro.

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

R$ 75.000 Total: 40.000 + 35.000

Desconto (Pacote)

7x R$ 10.000

Total: R$ 70.000

## Condições Comerciais - Pacote Completo com Dashboard

<!-- image -->

<!-- image -->

18 Semanas

2 Analistas e 1 Validador

## Impacto

Redução significativa do esforço manual diário no Contas a Pagar, com mais controle, menos risco e maior foco estratégico do time financeiro.

<!-- image -->

<!-- image -->

<!-- image -->

Investimento

R$ 90.000 Total: 40.000 + 35.000 + 15.000

Desconto (Pacote)

8x R$ 10.300

Total: R$ 82.400

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

(11) 94331 -2006

Lucas Moreno Pais

lucas.moreno@polijunior.com.br

(11) 95318-0679

Paulo Pastorelli

paulo.pastorelli@polijunior.com.br

(62) 99147-7991

Guilherme Antunes

guilherme.antunes@polijunior.com.br

<!-- image -->