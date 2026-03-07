<!-- image -->

## Transformando a Capacidade Analítica do A.C. Camargo com IA Generativa

Proposta de Parceria: Desenvolver um projeto piloto de IA generativa para apoiar a equipe na consulta e interpretação dos dados essenciais usados recorrentemente nas auditorias

16 de janeiro, 2025

<!-- image -->

Dados &amp; IA por Poli Júnior

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

Atualmente, a rotina da auditoria exige a consulta e consolidação de informações a partir de diferentes bases e registros,  reunindo  dados  necessários  para sustentar  análises , evidências e acompanhamentos recorrentes. Esse  processo  envolve  buscar  informações  em  múltiplos  locais,  cruzar  recortes  por  período  e  garantir consistência entre fontes - o que torna o acesso à informação mais operacional e menos fluido no dia a dia.

Como ponto de partida para estruturar esse cenário, existe uma base ampla em Excel (com cerca de 30 colunas e seleção por períodos) que concentra parte relevante das informações essenciais . Ao mesmo tempo, a empresa tem direcionado esforços para fortalecer uma cultura mais data driven , buscando aumentar a rastreabilidade , a padronização e o uso de dados e indicadores como suporte às decisões e às rotinas de auditoria.

<!-- image -->

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Na prática, a auditoria precisa buscar informações em múltiplas bases e registros, o que torna o processo mais demorado e fragmentado .  Além disso, existe um conjunto padrão e recorrente de dados que é necessário em praticamente toda auditoria -  consolidado  em  uma  grande  tabela.  Como  esse  levantamento não  é automatizado ,  a equipe acaba repetindo, a cada novo trabalho, o mesmo esforço de localizar , filtrar , conferir e interpretar essas informações essenciais.

Esse retrabalho consome tempo operacional , reduz o foco da equipe em análises mais profundas e aumenta o risco  de inconsistências ,  versões  diferentes  da  mesma  resposta  e  perda  de  contexto  entre  auditorias.  Como consequência,  também  fica  mais  difícil padronizar a  forma  de  extrair  e  apresentar  resultados,  garantir comparabilidade ao longo do tempo e responder com agilidade a demandas recorrentes - limitando a escala e a eficiência do processo de auditoria.

## Porque isso é relevante:

- Impacto direto em produtividade e prazo : o retrabalho recorrente de buscar e conferir os mesmos dados;
- Risco para consistência e governança : quando cada auditor consolida e interpreta dados manualmente, cresce a chance de divergências, versões diferentes para perguntas semelhantes e menor padronização dos resultados.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propõe desenvolver um projeto piloto de IA generativa focado no 'núcleo' de dados que aparece em praticamente toda auditoria - a base padrão consolidada na tabela em Excel. A partir dessa base essencial, será construído um agente de auditoria capaz de consultar , interpretar e devolver respostas em linguagem natural com consistência, reduzindo o retrabalho recorrente de busca e conferência manual.

Com essa automação, a empresa passa a conseguir acessar rapidamente informações-chave (por período, área, centro de custo e demais recortes), padronizar respostas e análises recorrentes, e gerar sínteses e indicadores prontos para apoiar auditorias e discussões internas. Na prática, isso libera tempo da equipe para atividades de maior valor (análise crítica, identificação de desvios e recomendações), aumenta a rastreabilidade das consultas e  acelera  a  capacidade  de resposta da  auditoria,  criando  uma  base  sólida  para  expansão  futura  para  outras fontes e rotinas.

## O que a A.C. Camargo poderia fazer com essa solução:

- Automatizar consultas e padronizar as auditorias recorrentes;
- Ganhar escala e foco analítico :  liberar  o  time  das  tarefas  operacionais  de  busca  e  consolidação  para  dedicar mais tempo à análise crítica.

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

|                                                                                          | Semanas7-8   | Semanas9-10   | Semanas11-12   |
|------------------------------------------------------------------------------------------|--------------|---------------|----------------|
| Desenvolvimentoda Interface Streamlit Desenvolvimentodo agenteQA Documentaçãoe validação | 4 semanas    | 3 semanas     | 1 semana       |

## Fase 1 - Entendimento do negócio e contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Alinhar todas as premissas e desarriscar o projeto desde o primeiro dia, validando os maiores desafios técnicos antes de iniciar o desenvolvimento em escala.

## Principais Atividades:

- Alinhamentos iniciais: Provisionar a infraestrutura e desktop necessária para o projeto;
- Levantamento das informações essenciais que sempre são usadas (ex: notificações de cirurgia ou eventos de quase erro);
- Enviar pedido de acesso à planilha/base de dados;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Marcar o Kick-Off (reunião inicial) e pontos de contato recorrentes;
- Entregável de Valor: Entrega de documentos consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Mapeamento e Inventário de Dados

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Identificar todas as fontes de dados necessárias para o agente - tabelas, métricas, pipelines, de-para - e validar sua disponibilidade e qualidade.

## Principais Atividades:

- Levantamento de tabelas e metadados relevantes (nome, granularidade, periodicidade);
- Mapeamento de colunas críticas (cliente, segmento, datas, indicadores);
- Marcação de dados duplicados, desatualizados ou irrelevantes;
- Identificação dos dados críticos para a resposta do chatbot;
- Entregável de Valor: Inventário completo das bases necessárias + mapa do fluxo de dados.

## Fase 3 - Desenvolvimento do agente QA

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Ensinar ao agente como o time realmente analisa indicadores e quais padrões lógicos ele deve seguir.

## Principais Atividades:

- Planejamento de arquitetura e framework utilizados para o agente (Ollama, vLLM);
- Realização de engenharia de prompt e definição dos outputs do modelo;
- Realização de engenharia de contexto para embasamento das respostas do modelo;
- Testagem contínua do agente e ajuste fino;
- Entregável de Valor: Conjunto de prompts, exemplos, padrões analíticos e respostas otimizadas.

## Fase 4 - Desenvolvimento da Interface Streamlit

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Tornar o agente acessível a toda a empresa via Streamlit, com uma interface dinâmica e intuitiva.

## Principais Atividades:

- Criação do da interface no Streamlit;
- Integração com o agente de IA;
- Definição da UX (experiência do usuário) do agente e state ;
- Validação estética e funcional com a equipe da A.C. Camargo e deploy local ;
- Entregável de Valor: Agente funcional integrado ao servidor local e acessível pela equipe.

## Fase 5 - Validação e Documentação Final

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Fornecer um documento para possíveis manutenções futuras do agente.

## Principais Atividades:

- Validação com a equipe da A.C. Camargo sobre a solução;
- Documentação do sistema para possibilitar futuros ajustes e alterações por parte da equipe;
- Apresentação final do projeto.
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções.

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Automatizar a consulta aos dados essenciais da auditoria

Transformar a base padrão em uma fonte de consulta rápida e confiável, reduzindo o tempo gasto com filtragens e conferências manuais e permitindo recuperar informações recorrentes com recortes por período e demais dimensões de auditoria, de forma consistente.

## Padronizar análises e aumentar a rastreabilidade dos resultados

Estruturar respostas e indicadores de modo repetível ao longo do tempo, diminuindo variações entre auditorias e entre analistas, garantindo histórico e justificativas claras para cada resultado, e  direcionando  mais  esforço  do  time  para  análise  crítica  e  recomendações  que  sustentem decisões data driven.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 2 Consultores de Dados por 11 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + A.C. Camargo:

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

A V.tal operava com painéis internos e automações dispersas, o que gerava preocupações de ineficiência na alta gestão.

## Solução

Essa dispersão limitava a otimização de tarefas e criava riscos de segurança com o uso de dados sigilosos em plataformas externas de chatbot. Uma solução unificada era crítica para acelerar a produtividade e garantir a governança dos dados.

<!-- image -->

## Impacto &amp; ROI

Foi desenvolvido um agente copiloto de IA generativa (utilizando Gemini na GCP) para apoiar a alta gestão. A solução economizou mais de 400 horas mensais (um valor superior a R$585.000 em recursos anualmente ), otimizando a produtividade e fortalecendo a cibersegurança.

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 16/01/2025; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

<!-- image -->

## Impacto

## Entregas principais

Reduzir significativamente o retrabalho operacional da auditoria

- Agente de IA corporativo disponível localmente
- Documentação para futuras manutenções

Condição: Aprovação verbal até 30/01/2026 e assinatura do contrato até 13/02/2026

## Investimento

6x R$7.300,00

Total: R$43.800

<!-- image -->

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

(11) 99128 - 5784

Matheus Haug

matheus.haug@polijunior.com.br

(34) 99811 - 4873

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(11) 99796-2706

Rodrigo Moussalli

rodrigo.moussalli@polijunior.com.br

(14) 99698-9621

Louise Moraes

louise.moraes@polijunior.com.br

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->