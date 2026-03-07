# Ferramenta de Enrquecimento de Atas e Mapeamento

Este README foi estruturado como um guia técnico para orientar o desenvolvimento, focando na integração de inteligência artificial e na arquitetura de dados para atender ao desafio do **Hackathon do NDados 2026.1** da **Poli Júnior**.

---

# 🤖 Guia Técnico: Enriquecedor de Atas com RAG e Deep Research

Este documento detalha a implementação técnica da solução voltada a automatizar a geração de atas estruturadas e o mapeamento de escopo para a equipe comercial.

## 🏗️ Arquitetura do Sistema

A solução utiliza uma abordagem de **Pipeline de IA Multimodal** para processar transcrições e enriquecer dados com contexto externo e histórico.

### 🧱 Stack Tecnológica

* 
**Interface:** Streamlit (Requisito obrigatório).


* **Storage:** * **MinIO:** Bucket para armazenamento de arquivos brutos (áudios e vídeos .mov/.mp4).
* **PostgreSQL:** Persistência de metadados dos cards do Pipedrive e atas geradas.
* **Qdrant:** Banco vetorial para busca semântica (RAG) de propostas anteriores.


* **Orquestração de IA:** LangChain ou CrewAI para gestão de agentes e prompts.

---

## 🛠️ Implementação do Processamento de IA

### 1. Deep Research (`get_context`)

**Objetivo:** Obter contexto de mercado sobre o cliente e o cargo do interlocutor.

* **Técnica:** Utilização de ferramentas de busca (como Tavily ou DuckDuckGo Search API) integradas a um LLM.
* **Prompting:** O modelo deve identificar tendências do setor da empresa e desafios comuns do cargo (ex: Gerente de Dados) para antecipar dores que podem surgir na ata.

### 2. Transcrição e Enriquecimento (`enrich_notes`)

**Objetivo:** Transformar vídeo/áudio em uma ata técnica estruturada no padrão Poli Júnior.

* **Transcrição:** Uso do modelo **Whisper** (OpenAI) ou **Gemini 1.5 Pro/Flash** (que suporta vídeo nativamente).
* **Enriquecimento:** O LLM processa a transcrição + briefing do vendedor + resultados do *Deep Research*.
* 
**Foco Técnico:** O prompt deve instruir a IA a detalhar especificamente pontos de **Ciência de Dados e IA**, alinhando o diagnóstico ao portfólio da Poli Júnior.



### 3. Mapeamento de Escopo

**Objetivo:** Verificação de conformidade e identificação de lacunas.

* **Lógica:** Comparar a ata gerada contra uma **Checklist de Qualificação** (lista de requisitos por solução).
* 
**Extração de Entidades:** Identificar o que já foi mapeado (Setores, Tech Stack, Budget) e o que está ausente (pontos de atenção), gerando o feedback para a equipe de projetos.



### 4. RAG de Propostas (Recuperação de Histórico)

**Objetivo:** Sugerir referências reais para facilitar o dimensionamento da proposta.

* **Processo:** 1. Vetorização das propostas antigas no **Qdrant**.
2. Conversão da ata atual em um *embedding* de consulta.
3. Recuperação das 3 propostas com maior similaridade de cosseno.

---

## 🔄 Fluxo de Dados na Interface (Streamlit)

1. **Input:** O usuário busca o card via API do Pipedrive. O sistema recupera os metadados e o link do Drive.


2. **Contexto Adicional:** Campo de texto/áudio para o vendedor adicionar "nuances" que não estão na gravação principal.
3. **Processamento:** Disparo do pipeline (Transcrição -> Pesquisa -> RAG).
4. 
**Output:** Visualização lado a lado da **Ata Enriquecida**, dos pontos faltantes de mapeamento e das **Propostas Similares**, com opção de exportar de volta para o Pipedrive.



---
