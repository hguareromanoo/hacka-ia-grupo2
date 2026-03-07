<!-- image -->

## Atendimento com IA Integrada ao Contexto do Cliente

Proposta de Parceria: Desenvolver e aprimorar o Atendimento Inteligente da Caveo capaz de absorver as principais demandas, especialmente nos meses de pico

<!-- image -->

Dados &amp; IA por Poli Júnior

3 de fevereiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Caveo vive um cenário de atendimento com alta sazonalidade e demanda crescente . Ao longo de boa parte do ano, o volume de tickets fica relativamente estável (em torno de 8-9 mil por mês), mas em alguns períodos especialmente em julho e no fim/início do ano - ocorrem picos expressivos, chegando a cerca de 15 mil em julho e ultrapassando 20 mil em janeiro.

Esses picos são impulsionados principalmente pela entrada de novos médicos após as formaturas, que chegam com  muitas  dúvidas  e  exigem  suporte  rápido  em  temas  como  contabilidade,  uso  do  produto  e  processos específicos. Hoje, a IA já absorve parte relevante do atendimento (aprox. 53%), mas ainda enfrenta limitações por falta de estruturação da base de conhecimento e por não ter integração suficiente com os sistemas internos.

<!-- image -->

junior

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Nos meses de pico, o volume de tickets cresce de forma abrupta e supera a capacidade do time humano de absorver  a  demanda  no  ritmo  necessário.  Isso  faz  com  que  a  fila aumente rapidamente e  os  indicadores  de atendimento  piorem  justamente  no  momento  mais  sensível  da  jornada  do  cliente:  quando  entram  muitos médicos  recém-formados,  cheios  de  dúvidas  e  com  necessidades  urgentes.  Na  prática,  o  tempo  de  primeira resposta  e  o  tempo  de  resolução disparam ,  o  atendimento  fica  sobrecarregado  e  a  experiência  do  cliente  se deteriora - porque o time precisa lidar com muito mais solicitações simultâneas do que consegue atender com qualidade e agilidade.

## Porque isso é relevante:

- Experiência  do  cliente  e risco  de  churn :  nos  picos,  o  atraso  no  atendimento  acontece  quando  a  urgência  do cliente é maior, aumentando frustração e a chance de trocar de fornecedor.
- Operação não  escalável : sem  'absorção' pelos canais automáticos, cada pico exige  esforço  humano desproporcional, elevando custo, estresse do time e dificultando sustentar crescimento.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A  Poli  Júnior  propõe  desenvolver  e  evoluir  o Atendimento  Inteligente da  Caveo  para  absorver  de  forma confiável as demandas dos meses de pico, reduzindo o transbordo para o time humano e mantendo o nível de serviço  estável  ao  longo  do  ano.  A  solução  foca  em  (1) estruturar e vetorizar a  base  de  conhecimento para elevar  a  capacidade  da  IA  em  responder  dúvidas  gerais  com  profundidade,  (2) integrar a  IA  a  informações internas  para  atender  casos  específicos  com  autonomia,  e  (3) priorizar as  principais  causas  de  pico  para 'achatar' o volume no atendimento humano. Com isso, a Caveo ganha agilidade, previsibilidade operacional e uma experiência mais consistente para o cliente, mesmo nos períodos de maior demanda.

## O que a Caveo poderia fazer com essa solução:

- Achatar os picos e estabilizar o atendimento ao longo do ano: reduzir drasticamente o transbordo para humanos nos meses críticos, mantendo tempos de primeira resposta e resolução em um patamar estável;
- Transformar o  suporte  em alavanca de  produto  e  retenção:  usar  o  Atendimento  Inteligente  para  entregar respostas mais rápidas e personalizadas, aumentando satisfação e reduzindo risco de churn.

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

## Nossa Abordagem

<!-- image -->

<!-- image -->

## Fase 1 - Imersão no contexto

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Entendimento profundo de como o processos de atendimento funcionam hoje dentro da Caveo

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Caveo;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Conexão dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Habilitar o Atendimento Inteligente a consultar informações necessárias para responder casos específicos com segurança e consistência.

## Principais Atividades:

- Mapeamento de fontes e necessidades de dado: identificar quais informações precisam ser consultadas;
- Desenho e priorização de integrações : definir quais endpoints/APIs serão integrados primeiro;
- Implementação das conexões técnicas : configurar acessos e realizar chamadas de teste às APIs;
- Entregável de Valor: Documentação técnica com fontes, endpoints e campos retornados.

## Fase 3 - Criação de Embeddings e Indexação Vetorial

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Estruturar o conhecimento da Caveo em um formato que permita à IA recuperar respostas com alta precisão e contexto.

## Principais Atividades:

- Pré-processamento e estruturação : limpeza do texto e padronização de termos;
- Geração de embeddings : escolher o melhor modelo de embeddings compatível com a GCP;
- Indexação vetorial : configurar e popular o repositório/índice vetorial (com metadados), definindo estratégia de busca híbrida e filtros;
- Entregável de Valor: Índice vetorial publicado e validado (com embeddings gerados, metadados e estrutura de busca definida).

## Fase 4 - Criação da pipeline de alimentação do agente

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Construir o fluxo que alimenta o agente com o contexto certo em tempo real via RAG.

## Principais Atividades:

- Desenho da arquitetura do fluxo do agente: definir como a IA decide entre usar base de conhecimento ou escalar para humano (roteamento e regras);
- Implementação do RAG : conectar o agente ao índice vetorial e parametrizar busca;
- Guardrails e políticas de resposta: regras anti-alucinação (responder só quando houver evidência) e mensagens padrão quando faltar dado;
- Entregável de Valor: Pipeline RAG junto com integrações operando de ponta a ponta.

## Fase 5 - Confecção do agente

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Desenvolver o agente de Atendimento Inteligente com comportamento consistente e confiável, definindo a lógica conversacional.

## Principais Atividades:

- Desenho dos fluxos conversacionais prioritários;
- Definir a LLM prioritária que mais se encaixa no contexto dos dados da Caveo;
- Teste e calibração : ajustar prompts e limiares de confiança;
- Entregável de Valor: Agente de IA conversacional configurado e homologado.

## Fase 6 - Deploy do BOT no sistema interno

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Colocar o Atendimento Inteligente em operação com segurança e estabilidade, integrando-o ao ambiente e aos canais de atendimento.

## Principais Atividades:

- Preparação do ambiente de produção : configuração de credenciais, variáveis e permissões;
- Implantação do agente e do pipeline: publicar o serviço do agente (RAG + integrações);
- Integração com o canal de atendimento: conectar ao fluxo operacional (Zendesk), definir handoff para humano, passagem de contexto, tags e registro de interações;
- Entregável de Valor: IA em produção integrada ao canal de atendimento.

## Fase 7 - Validação e Documentação Final

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da ferramenta para uso contínuo pela equipe da Caveo.

## Principais Atividades:

- Validação com a equipe da Caveo sobre a solução;
- Documentação do processo de construção do agente de IA;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Aumentar a taxa de resolução do Atendimento Inteligente

Elevar  a  capacidade  da  IA  de  resolver  mais  atendimentos  com  profundidade  e  precisão, reduzindo dúvidas não respondidas e melhorando a qualidade das respostas a partir de uma base de conhecimento bem estruturada e vetorizada.

## Reduzir o transbordo para o time humano nos meses de pico

Diminuir a sobrecarga operacional nos meses de pico ao automatizar as principais demandas recorrentes  e  habilitar  respostas  com  contexto  do  cliente,  mantendo  tempos  de  resposta  e experiência do cliente estáveis mesmo com aumento de volume.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 2 Consultores de Dados por 15 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Caveo:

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

## V.tal

Economizando Mais de 4800 Horas Anuais com um Agente Copiloto de IA Generativa

## Problema

A V.tal operava com painéis e automações internas dispersas, gerando ineficiência e uma crescente preocupação na alta gestão. Essa fragmentação não apenas limitava a produtividade, mas também criava uma séria vulnerabilidade de segurança, com dados sigilosos sendo expostos em chatbots públicos, causando preocupação sobre a governança e o risco cibernético.

## Solução

Para unificar a inteligência e garantir a governança, foi desenvolvido um agente copiloto de IA generativa customizado. Utilizando o Gemini na GCP, a solução foi integrada à nuvem da V.tal através de uma nova interface em Power Apps, capacitando a alta gestão com funcionalidades de análise inteligente de documentos, geração de conteúdo e outras tarefas estratégicas em um ambiente seguro.

<!-- image -->

## Impacto &amp; ROI

A solução centralizada otimizou o tempo de mais de 200 funcionários da alta  gestão  e  3.000  funcionários  das equipes, impulsionando a estratégia.

- Economia  de  mais  de 4.800  horas anuais ,  convertendo-se  em  mais  de R$585.000 anualmente em recursos estratégicos .
- Fortalecimento da cibersegurança ao  eliminar  o  uso  de  ferramentas externas e posicionamento da V.tal à frente no mercado de IA.

<!-- image -->

## Cases de Sucesso

<!-- image -->

## Problema

A LEO RAD, uma empresa de laudos radiológicos, possuía um modelo de reconhecimento de voz que sofria com jargões médicos e sotaques, gerando imprecisões que frustravam os médicos usuários. Essa falha impedia que a solução SaaS fosse mais robusta, criando o risco de insatisfação e perda de clientes (churn), e uma preocupação constante sobre a competitividade do produto.

## Solução

Em uma parceria de escopo aberto, foi executado um aprimoramento profundo do modelo de IA. O projeto incluiu a validação e tratamento de 10 mil laudos, o desenvolvimento de uma aplicação de transcrição em tempo real com o modelo da Azure e a criação de 1.000 novos casos de substituição (regex) e uma base de treino com 8 milhões de frases.

<!-- image -->

## Impacto &amp; ROI

O trabalho resultou em uma melhoria significativa na performance do produto principal da LEO RAD.

- Melhoria da assertividade geral em mais de 3% e um aumento de 30%  na  assertividade  de  termos médicos específicos.
- Potencial  de  redução  de  churn  e fortalecimento da posição competitiva através de uma solução tecnologicamente superior.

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

<!-- image -->

Impacto Redução de sobrecarga do time humano, diminuir risco de churn e apoio ao crescimento da Caveo

<!-- image -->

Investimento

8x R$8.562,5

Total: R$68.500

## Entregas Principais

- Agente de atendimento inteligente
- Documentação para futuras manutenções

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

Coordenador de projetos

Lucas Reis

lucas.reis@polijunior.com.br

(11) 99183-3542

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