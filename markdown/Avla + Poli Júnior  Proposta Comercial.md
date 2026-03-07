<!-- image -->

## Agente de IA para Triagem e Qualificação de Demandas

Proposta de Parceria: Desenvolver uma solução de IA para automatizar a recepção e qualificação de demandas, reduzindo SLA e aumentando eficiência do time.

<!-- image -->

Dados &amp; IA por Poli Júnior

11 de fevereiro, 2026

<!-- image -->

## Compreendendo o Cenário Atual

<!-- image -->

## Situação:

A Avla opera com seguros voltados ao público PJ, em especial o Seguro Garantia, onde a velocidade de resposta é  um fator  competitivo  determinante .  Uma  parte  relevante  das  demandas  de  maior  valor  chega  pelo  canal interno, tipicamente via e-mail de corretores, com informações no corpo do e-mail e em anexos que precisam ser lidos e interpretados.

Hoje, a primeira recepção da demanda é feita por um time humano , que precisa entender o tipo de solicitação, extrair  dados-chave e então encaminhar para a esteira correta. Esse fluxo é essencial para garantir agilidade , mas ainda depende de atividades manuais e repetitivas , que consomem tempo operacional e adicionam SLA ao processo.

<!-- image -->

junior

## O Custo: Uma Barreira à Operação e Inovação

<!-- image -->

## Complicação:

Hoje, a primeira recepção da demanda (placement) na Avla ainda é um processo manual e operacionalmente pesado :  o  time  precisa  ler  o  e-mail  do  corretor,  interpretar  as  informações  e  anexos,  classificar  o  tipo  de solicitação, preencher o card no CRM (Salesforce) e então direcionar para a esteira correta de análise. Esse fluxo, apesar  de padronizável ,  vira  um  gargalo  porque  depende  de atenção  humana e tempo  de  execução para tarefas repetitivas.

O problema é que esse gargalo aparece logo no início do funil, adicionando ~4 horas úteis de SLA antes mesmo da análise começar. Em Seguros, onde o mercado é intenso e o first  mover tem vantagem ,  esse  atraso  pode significar perder espaço na negociação , reduzir poder de equiparação de taxa e até perder a janela em que o corretor consolida propostas para o cliente final.

<!-- image -->

## A Resolução e O Novo Caminho

<!-- image -->

## Resolução:

A Poli Júnior propõe implementar um Agente de IA que automatize a primeira recepção das demandas via email,  lendo corpo e anexos ,  extraindo  informações-chave,  classificando  o  tipo  de  solicitação  e  criando automaticamente o registro no CRM com campos preenchidos e roteamento para a esteira correta. Com isso, a Ávila reduz o SLA inicial (~4h úteis), padroniza a qualificação e acelera o envio de propostas. Além do ganho operacional ,  a  proposta estabelece uma parceria estruturada com a Poli Júnior/USP, aproximando a Avla do ecossistema da Escola Politécnica e criando um canal contínuo de relacionamento com talentos .

## O que a Avla poderia fazer com essa solução:

- Acelerar o funil  comercial e aumentar  conversão :  reduzir  o  tempo  entre  demanda  recebida  e  resposta, elevando competitividade e capturando mais oportunidades;
- Escalar  operação e fortalecer a  marca    na USP :  absorver  crescimento  com  mais  eficiência  e,  em  paralelo, consolidar uma parceria com a Poli que apoie atração de talentos e relacionamento de longo prazo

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

Objetivo Estratégico: Entendimento profundo de como o processos de atendimento da Avla funcionam hoje.

## Principais Atividades:

- Entender os pontos focais do projeto com a equipe;
- Realizar alinhamentos iniciais com a equipe da Avla;
- Elaborar o cronograma ;
- Obtenção de acesso às fontes de dados;
- Início do projeto somente mediante ao recebimento das informações e liberações necessárias.
- Entregável de Valor: Entrega de documento consolidando roadmap do projeto e planos de ação, garantindo um caminho claro e seguro para a fase de desenvolvimento.

## Fase 2 - Mapeamento dos Fluxos

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico: Mapear em detalhe o fluxo atual de recepção/qualificação de demandas (e-mail → CRM → roteamento) e desenhar o fluxo-alvo com IA.

## Principais Atividades:

- Levantamento do AS-IS : como a demanda chega (Gmail), como é lida, quais dados são extraídos (corpo/anexos), como é classificada e como vira um card no Salesforce;
- Definição do TO-BE com IA: definir as etapas a serem automatizadas;
- Construção do dicionário de campos do CRM e regras de preenchimento;
- Entregável de Valor: Processo AS-IS e TO-BE definido e pronto para ser desenvolvido.

## Fase 3 - Conexão dos dados

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Habilitar tecnicamente o fluxo do projeto conectando as fontes necessárias para que o agente consiga realizá-lo.

## Principais Atividades:

- Configurar acesso e integração com Gmail/Google Workspace;
- Configurar integração com o Salesforce para: criação de registros, preenchimento de campos e roteamento para filas;
- Validar permissões, autenticação e conformidade;
- Entregável de Valor: Conectores e pipelines operacionais em ambiente de desenvolvimento para Gmail (e-mails + anexos) e Salesforce (criação/roteamento de demandas).

## Fase 4 - Criação de Embeddings e Indexação Vetorial

<!-- image -->

## Duração: 4 Semanas

Objetivo Estratégico: Padronizar e estruturar o conteúdo vindo dos e-mails e construir uma base vetorial com regras e exemplos, para que o agente consiga classificar demandas com alta acurácia.

## Principais Atividades:

- Pré-processamento e normalização dos e-mails: limpar ruídos, separar assunto/anexos e padronizar o formato de entrada do agente;
- Tratamento de anexos: extração de texto, padronização do output e associação ao e-mail original;
- Geração de embeddings e criação do índice vetorial somado à estratégia de busca;
- Entregável de Valor: Pipeline de pré-processamento, normalização e uma base vetorial pronta com regras e exemplos, validada e preparada para ser consumida na construção do agente.

## Fase 5 - Criação da pipeline de alimentação do agente

<!-- image -->

## Duração: 2 Semanas

Objetivo Estratégico: Construir o fluxo que alimenta o agente com o contexto certo em tempo real via RAG.

## Principais Atividades:

- Desenho da arquitetura do fluxo do agente: definir como a IA decide entre usar base de conhecimento ou escalar para humano (roteamento e regras);
- Implementação do RAG : conectar o agente ao índice vetorial e parametrizar busca;
- Implementar orquestração para garantir escala e resiliência;
- Entregável de Valor: Pipeline RAG junto com integrações operando de ponta a ponta.

## Fase 6 - Confecção do agente

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Desenvolver o agente de IA capaz de interpretar e-mails e anexos, classificar a demanda e gerar a ação final.

## Principais Atividades:

- Definir o comportamento do agente (prompts, ferramentas, regras de negócio, formato de saída)
- Implementar os módulos de classificação;
- Integrar com RAG (consulta à base vetorial) para apoiar decisões com regras e exemplos similares;
- Entregável de Valor: Agente de IA funcional em ambiente de homologação, integrado ao pipeline e ao RAG.

## Fase 7 - Deploy do BOT na AWS

<!-- image -->

## Duração: 3 Semanas

Objetivo Estratégico: Colocar a solução em produção na AWS com segurança, estabilidade e escalabilidade, garantindo que o agente opere de ponta a ponta.

## Principais Atividades:

- Preparação do ambiente de produção : configuração de credenciais, variáveis e permissões;
- Implantação do agente e do pipeline: publicar o serviço do agente (RAG + integrações);
- Integração com o canal de atendimento: conectar ao fluxo operacional;
- Entregável de Valor: IA em produção com integrações ativas.

## Fase 8 - Validação e Documentação Final

<!-- image -->

<!-- image -->

## Duração: 1 Semana

Objetivo Estratégico : Garantir a confiabilidade, transparência e usabilidade da ferramenta para uso contínuo pela equipe da Avla.

## Principais Atividades:

- Validação com a equipe da Avla sobre a solução;
- Documentação do processo de construção do agente de IA;
- Apresentação final do projeto;
- Entregável de Valor: Entrega de documentos com toda a explicação do projeto e documentação técnica para facilitar futuras manutenções

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

## Automatizar a primeira recepção de demandas para reduzir SLA e acelerar conversão

Implementar  um  agente  de  IA  que  leia  e-mails  e  anexos,  extraia  as  informações-chave  e registre/roteie a demanda no CRM, reduzindo o tempo operacional e aumentando a velocidade de resposta.

## Fortalecer a aproximação da Avla com a USP para atração e relacionamento com talentos

Estabelecer uma parceria com a Poli Júnior que gere interação contínua com alunos da Escola Politécnica, criando um canal de proximidade, além de ampliar a presença e reconhecimento da Ávila dentro do ecossistema USP.

## Agenda

Nossa Abordagem Proposta

## Equipe do Projeto e Estrutura Equipe do Projeto e Estrutura

Porque a Poli Júnior?

Condições Comerciais

<!-- image -->

## Equipe Dedicada ao Projeto do Agente e Parceria

## 2 Consultores de Dados por 18 semanas

- Graduandos Engenheiros Politécnicos da USP
- 1 Validador Técnico representante de Customer Success (CS)
- Membro sênior de projetos na empresa

## Alinhamentos pré-projeto - Poli Júnior + Avla:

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

A equipe da Brasif estava sobrecarregada com um processo manual de extração de dados de documentos fiscais, uma tarefa lenta, repetitiva e suscetível a erros.

## Solução

Desenvolvemos uma solução de automação inteligente, criando um script em Python integrado a um modelo de IA (Llama 4 Scout). O sistema foi arquitetado em quatro camadas lógicas para identificar fornecedores, classificar tipos de documento e extrair dados de forma autônoma, incluindo um mecanismo de fallback para PDFs baseados em imagem.

<!-- image -->

## Impacto &amp; ROI

A implementação do projeto equipou a empresa com uma nova capacidade estratégica. A eliminação completa das tarefas manuais de extração de dados para os documentos processados, liberando a equipe para atividades de maior valor analítico e garantindo a confiabilidade do processo automatizado.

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
5. Essa proposta comercial possui validade de 20 dias a contar da data de sua apresentação 11/02/2026; 5.
6. O projeto poderá ser iniciado até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado 9.

<!-- image -->

## Condições Comerciais

## Impacto

Redução do SLA de 4 horas, diminuir risco de churn e apoio ao crescimento da Avla

<!-- image -->

## Entregas Principais

- Agente de IA para primeira demanda
- Documentação para futuras manutenções

<!-- image -->

## Investimento

9x R$8.000,00

Total: R$72.000

Condição: Aprovação verbal até 01/03/2026 e assinatura do contrato até 11/03/2026

## Nosso Contato e Próximos Passos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Coordenadora de Negócios

Fernanda Guarato

fernanda.guarato@polijunior.com.br

(34) 99811-4873

Consultora de Negócios

Camila Santiago

camila.santiago@polijunior.com.br

(62) 99245-8622

Analista Sênior

Guilherme Antunes

guilherme.antunes@polijunior.com.br

(62) 99147-7991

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

<!-- image -->

<!-- image -->