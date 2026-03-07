<!-- image -->

Projetos de engenharia personalizados para o seu negócio.

PROPOSTA COMERCIAL - CMAA

<!-- image -->

## Quem Somos?

<!-- image -->

<!-- image -->

A Poli Júnior é uma instituição constituída por alunos de Graduação da Escola Politécnica da USP.

Localizados na melhor faculdade de engenharia da América Latina, contamos com um histórico e projetos de sucesso em diversas áreas da engenharia e mentes capacitadas, o que nos oferece embasamento para a condução de nossas atividades.

Buscamos um relacionamento próximo com nossos clientes e desenvolvemos soluções para seu projeto de forma personalizada .

## Quem Conta com Nossas Soluções?

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

v.ta

<!-- image -->

<!-- image -->

## Nossos Indicadores

+

1100 93%

Projetos Concluídos

Índice de Satisfação (NPS)

<!-- image -->

1 a

Empresa Júnior do País

## Diagnóstico

<!-- image -->

<!-- image -->

A CMAA, apesar de referência no setor de energia, possui uma lacuna relevante na padronização, captura e  consolidação  do  conhecimento  gerado  em  reuniões  estratégicas,  especialmente  nas  etapas  de definição e especificação de projetos.

Atualmente, informações críticas são discutidas de forma distribuída entre múltiplos stakeholders, sem uma  garantia  consistente  de  registro  estruturado,  o  que  aumenta  o  risco  de  perda  de  informações, desalinhamentos de entendimento e retrabalho ao longo do processo de registro de informações.

Além disso, existe uma preocupação clara com compliance, confidencialidade e custo, o que limita o uso de  soluções  genéricas  de  mercado  e  reforça  a  necessidade  de  uma  abordagem  integrada  ao ecossistema Microsoft já licenciado (Teams, principalmente), com inteligência artificial aplicada de forma segura e controlada.

## Dores Identificadas

<!-- image -->

<!-- image -->

- Perda de informação: Decisões, requisitos e direcionamentos críticos discutidos em reuniões não são capturados de forma automatizada e estruturada, o que aumenta o risco de perda de informações, lacunas de entendimento e retrabalho em processos que dependem diretamente dessa etapa.
- Baixa eficiência operacional na documentação de projetos: A consolidação manual das informações consome  tempo  excessivo  das  equipes,  reduz  o  foco  em  atividades  estratégicas  e  impacta diretamente prazos e qualidade das entregas, em função do retrabalho e da ocorrência de erros ao longo desse processo.
- Necessidade  de  acompanhar  a  evolução  do  mercado  em  IA: Soluções  baseadas  em  Inteligência Artificial tornaram-se um requisito de mercado para eficiência e competitividade. Para acompanhar essa  evolução,  a  CMAA  precisa  adotar  soluções  de  IA  que  conciliem  performance,  compliance  e segurança, integradas ao ecossistema Microsoft já existente.

## Principais Objetivos

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Automatizar a Captura e a Estruturação do Conhecimento Gerado em Reuniões

Garantir que decisões, requisitos e direcionamentos discutidos em reuniões sejam automaticamente  registrados,  organizados  e  padronizados,  reduzindo  perdas  de  informação, desalinhamentos e retrabalho ao longo do ciclo de projetos.

## Elevar a Eficiência e a Governança por meio de IA Segura e Integrada

Aumentar a produtividade da equipe responsável e a qualidade das entregas por meio do uso de Inteligência Artificial integrada ao ecossistema Microsoft, assegurando compliance, confidencialidade e escalabilidade, em linha com as exigências do mercado e da CMAA.

<!-- image -->

<!-- image -->

<!-- image -->

Após a validação com a equipe de projetos, levando em conta as informações fornecidas, as dores e os objetivos do projeto, foram dimensionadas as seguintes etapas técnicas para a proposta comercial:

<!-- image -->

## Etapa 1 - Imersão no Contexto

<!-- image -->

<!-- image -->

Objetivo: Alinhar expectativas, definir arquitetura e padronizar o modelo de ata conforme as necessidades da CMAA.

<!-- image -->

- Entendimento dos pontos focais do projeto e alinhamentos de expectativas com a equipe da CMAA;

<!-- image -->

<!-- image -->

<!-- image -->

Recebimento da conta na Azure e no Teams (O projeto se inicia mediante o recebimento efetivo desses acessos);

- Início do projeto somente mediante o recebimento das informações e acessos necessários.
- Desenho detalhado da Arquitetura da Solução;
- Mapeamento do formato de ata desejado e coleta de vocabulário técnico (siglas, nomes de projetos) para personalização da transcrição.

## Etapa 2 - Setup da Azure

<!-- image -->

Objetivo: Estruturar um ambiente seguro, governado e escalável para suportar a solução.

- Criação do ambiente Azure com resource groups dedicados, Azure Key Vault para gestão segura de credenciais, Application Insights para observabilidade, budgets de custo e políticas de governança;
- Criação da aplicação (App Registration) com as permissões de API (Graph API) necessárias;
- Provisionamento dos serviços (Azure AI Speech, Azure Communication Services, Azure Functions);
- Criação de um banco de dados (Azure Table Storage) para controle de estado das solicitações.

<!-- image -->

## Etapa 3 - Integração da Aplicação no Teams

<!-- image -->

Objetivo: Permitir que o bot opere nas reuniões, capturando dados e garantindo rastreabilidade do solicitante.

<!-- image -->

Desenvolvimento do "Bot Runner" em Python (via ACS SDK) para aceitar convites, ingressar na chamada e gerenciar o ciclo de vida da conexão;

<!-- image -->

<!-- image -->

Implementação de rotina para capturar o Object ID do usuário solicitante no momento do ingresso e persistir esse dado para o roteamento futuro da ata;

Configuração dos gatilhos de evento (Event Grid) para início e fim de gravação, garantindo a geração segura do arquivo de áudio na nuvem.

<!-- image -->

## Etapa 4 - Processamento de Áudio e Transcrição

<!-- image -->

Objetivo: Converter áudio em texto estruturado e preparado para análise inteligente.

<!-- image -->

- Automação (Function App) que detecta a conclusão da gravação, recupera o arquivo do Blob Storage e inicia o processamento assíncrono;
- Conversão do áudio em texto utilizando Azure AI Speech, com ativação do recurso de
- diarização (identificação de falantes) e dicionário customizado;
- Aplicação de scripts de limpeza para remoção de marcas de hesitação e normalização do texto bruto para otimizar a leitura pela IA generativa.

<!-- image -->

<!-- image -->

<!-- image -->

## Etapa 5 - Geração de Atas e Envio 1:1

<!-- image -->

Objetivo: Gerar atas executivas com decisões e ações, entregues automaticamente ao solicitante.

<!-- image -->

- Desenvolvimento e validação de prompts (Engenharia de Prompt) no Azure OpenAI, focados na extração de resumos, pontos de decisão e action items;
- Desenvolvimento do módulo de entrega que consulta o ID do solicitante (armazenado na etapa 3), localiza o chat privado via Graph API e posta o conteúdo formatado;
- Implementação de mecanismos de retry (reenvio automático) para falhas de rede e estruturação de logs de erro.

<!-- image -->

<!-- image -->

<!-- image -->

## Etapa 6 - Validação e Documentação Final

<!-- image -->

Objetivo: Validar a solução, realizar ajustes finais e formalizar a documentação para uso contínuo.

- Realização de testes em reuniões reais, buscando lacunas de usabilidade e precisão;
- Refinamento final dos prompts e parâmetros da aplicação com base nos testes;
- Validação final com a equipe da CMAA;
- Documentação técnica, apresentação e entrega final do projeto para a CMAA.

<!-- image -->

<!-- image -->

## Abordagem

<!-- image -->

<!-- image -->

## Abordagem

## Semanas 8 a 16

<!-- image -->

<!-- image -->

<!-- image -->

## Equipe do Projeto

- Gerente  de  Projetos: Responsável  pelos  processos  burocráticos  e pelo arranjo do projeto.
- Coordenador/Validador: Responsável direto pela garantia de qualidade das entregas e execução.
- Par  de  Analistas: Responsáveis  pelo  desenvolvimento  do  agente copiloto, o qual transcreve as reuniões de projeto e as consolida em documentos sobre cada oportunidade.

<!-- image -->

<!-- image -->

<!-- image -->

## Acompanhamento

<!-- image -->

- Nossa equipe pede, no mínimo, uma reunião semanal para reports dos estudos e definições de metas para a próxima semana;
- Grupos no whatsapp e email abertos em horário comercial para alinhamentos e retirada de dúvidas;
- Com  viabilidade  de  tempo  e  percurso, visitas  presenciais são  bem-vindas  e enriquecem a relação empresa-universidade ;
- Ao  final  do  projeto,  é  entregue  uma  apresentação  sintetizando  todo  o  estudo realizado, e apresentado à toda equipe pertinente.

<!-- image -->

## Modelo de Atuação

<!-- image -->

<!-- image -->

Com base nos objetivos do projeto, a proposta comercial adota o modelo de escopo fechado, cuja principal característica é o compromisso com uma entrega final, neste caso, com o Agente Copiloto de Transcrição e Documentação de Reuniões de Projetos.

Nesse sentido, o modelo é estruturado na seguinte forma:

- Reuniões Internas Semanais de Planning e Review
- Reunião Semanal de Report junto à equipe da CMAA

Cabe ressaltar que, ao longo das reuniões de Report, serão apresentados os avanços semanais da  equipe  da  Poli  Júnior  à  equipe  da  CMAA,  garantindo  validação  contínua  e  alinhamento constante durante toda a execução do projeto.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

McKinsey &amp; Company

BAIN &amp; COMPANY

VISAGIO

accenture V accenture

stone

Safra

5

idnoibo elc O

OliverWyman

Soluções implementadas que geram resultados reais.

<!-- image -->

<!-- image -->

<!-- image -->

## Problema

A Riachuelo operava com um ambiente Databricks descentralizado, onde estruturas legadas e modernas coexistiam, gerando altos custos, complexidade operacional e dificultando a exploração de dados e a adoção de novas tecnologias de

## Solução

Foi realizada uma migração estratégica para um ecossistema de dados unificado, com adaptação dos pipelines da Azure e implantação de um datalake moderno, habilitando novas capacidades de IA e IA generativa, apoiadas por novas tabelas, scripts e documentação.

<!-- image -->

## Resultado

A Riachuelo implementou um ambiente de dados moderno e escalável, aumentando a eficiência operacional e reduzindo custos de infraestrutura. Essa base elevou a maturidade digital da empresa e viabilizou novas frentes de inovação, incluindo o uso de inteligência artificial.

<!-- image -->

## Problema

A V.tal operava com painéis e automações internas dispersas, o que gerava ineficiência, baixa produtividade e preocupações na alta gestão quanto à segurança e à governança, diante da exposição de dados sensíveis em ambientes públicos.

## Solução

Para unificar a inteligência e assegurar a governança, foi desenvolvido um agente copiloto de IA generativa customizado, integrado à GCP com Gemini e disponibilizado via Power Apps, permitindo à alta gestão realizar análises de documentos e geração de conteúdo em um ambiente seguro.

<!-- image -->

## Resultado

A solução centralizada otimizou o tempo de mais de 200 funcionários da alta gestão e 3.000 funcionários das equipes, impulsionando a estratégia. São economizadas mais de 4.800 horas no ano, as quais significam R$585.000,00 salvos anualmente.

<!-- image -->

## Problema

A LEO RAD, uma empresa de laudos radiológicos, possuía um modelo de reconhecimento de voz que sofria com jargões médicos e sotaques, gerando imprecisões que frustravam os médicos usuários. Essa falha impedia que a solução SaaS fosse mais robusta, criando o risco de insatisfação e perda de clientes (churn), e uma preocupação constante sobre a competitividade do produto.

## Solução

Em uma parceria de escopo aberto, foi executado um aprimoramento profundo do modelo de IA. O projeto incluiu a validação e tratamento de 10 mil laudos, o desenvolvimento de uma aplicação de transcrição em tempo real com o modelo da Azure e a criação de 1.000 novos casos de substituição (regex) e uma base de treino com 8 milhões de frases.

## Resultado

O trabalho resultou em uma melhoria significativa na performance do produto principal da LEO RAD, com aumento de mais de 3% na assertividade geral e um ganho expressivo de 30% na assertividade de termos médicos específicos. Além disso, a iniciativa trouxe potencial de redução de churn e fortalecimento da posição competitiva da empresa, por meio de uma solução tecnologicamente superior.

<!-- image -->

## Condições Comerciais

<!-- image -->

1. No decorrer do projeto, serão realizadas reuniões entre a equipe da Poli Júnior e o cliente para coleta de dados, discussão do andamento do projeto e apresentação de resultados - o cliente se compromete em ter disponibilidade para tais encontros e troca de informações;
2. As atividades têm início e fim a partir das datas que serão estabelecidas no contrato, documento elaborado mediante a aprovação desta proposta por ambas as partes, Poli Júnior e cliente; 2.
3. As informações contidas nesta proposta são confidenciais, não devendo ser utilizadas ou apresentadas por qualquer outra pessoa sem o consentimento de ambas as partes; 3.
4. A equipe da Poli Júnior não trabalhará durante as semanas de prova da Escola Politécnica; 4.
5. Essa proposta comercial possui validade de 30 dias a contar da data de seu envio 12/02/2026; 5.
6. O projeto poderá ser iniciado em até 30 dias após a assinatura do contrato; 6.
7. A contratante deve agir com respeito a todos os envolvidos no serviço em questão, sob pena de rescisão do contrato; 7.
8. Serão realizadas coletas de satisfação em relação ao projeto no decorrer da execução e ao final do projeto; 8.
9. No caso de atraso no pagamento de até 10 dias úteis, o projeto será congelado, com retomada prevista em até 5 dias úteis após o devido pagamento ter sido realizado. 9.

## Proposta Comercial

Equipe

1 Coordenadores 2 Analistas

<!-- image -->

## Entrega Principal

Agente Copiloto de Transcrição e Documentação de Reuniões de Projetos

Investimento

6x R$12.550,00

Total: R$75.300

## Nosso Contato

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

+55 11 98953 - 3553

Felipe Stathourakis Chiaradia Braga (Líder Comercial)

felipe.braga@polijunior.com.br

+55 27 99269 - 9326

Francisco Caetano Lima (Coordenador de Projetos)

francisco.lima@polijunior.com.br

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Julia Pinto Iurkas (Consultora de Negócios)

+55 11 93437-2967

julia.iurkas@polijunior.com. br