# Ferramenta de Enriquecimento de Atas e Mapeamento

Este README foi estruturado como um guia técnico para orientar o desenvolvimento, focando na integração de inteligência artificial e na arquitetura de dados para atender ao desafio do **Hackathon do NDados 2026.1** da **Poli Júnior**.

---

## 🤖 Guia Técnico: Enriquecedor de Atas Multimodal

Este documento detalha a implementação técnica da solução voltada a automatizar a geração de atas estruturadas e o mapeamento de escopo para a equipe comercial, utilizando processamento de mídia em nuvem e RAG.

### 🏗️ Arquitetura do Sistema

A solução utiliza uma abordagem de **Pipeline de IA Multimodal** para processar transcrições (áudio/vídeo/documentos) e enriquecer os dados do CRM (Pipedrive) com contexto externo e histórico.

#### 🧱 Stack Tecnológica
* **Interface:** `Streamlit` (Aplicação interativa para o vendedor).
* **Storage Raw (Bucket):** `MinIO` operado via Docker (`docker-compose`) para receber arquivos de mídia temporários antes do processamento.
* **Processamento de Pipeline:** 
  * `AssemblyAI`: API robusta para transcrição fonética de áudios (usando modelos *universal-3-pro*).
  * `Docling`: Extração de contexto de PDFs/Documentos locais e em nuvem para conversão em Markdown estruturado.
* **Orquestração de IA:** `LangGraph` + `Pydantic_AI` (Gerenciamento de ramificações, agentes independentes e state tracking).
* **Persistência / Busca:** PostgreSQL + Pipedrive API (Mapeamento de cards) + Qdrant (Banco vetorial para RAG).

---

## 🚀 Como Executar o Projeto Localmente

### 1. Pré-requisitos
- Python 3.12+ (recomendado gerenciar via `venv`).
- Docker Desktop (Para rodar o MinIO e serviços futuros).
- Git.

### 2. Configurando o Ambiente
Faça o clone do repositório, instale as dependências e inicie o ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Crie o arquivo `.env` baseado no arquivo de exemplo e insira suas credenciais:
```bash
cp .env.example .env
```
*(Preencha variáveis cruciais como `PIPEDRIVE_API_KEY`, `ASSEMBLYAI_API_KEY`, e senhas do `MinIO`)*.

### 3. Rodando o MinIO via Docker
Inicie o contêiner do armazenamento de mídias brutas. O script já cria automaticamente o bucket local `temp-uploads`.
```bash
docker compose up -d
```

### 4. Rodando a Interface
Com os serviços rodando e as chaves no lugar, inicie o Streamlit:
```bash
streamlit run app.py
```
Acesse a URL (geralmente `http://localhost:8501`) no seu navegador.

---

## 🛠️ Orquestração LangGraph (Pipeline IA)

O arquivo central `graph_skeleton.py` dita a orquestração do pipeline multi-agente construído sob a biblioteca LangGraph. As especificações de cada nó estão detalhadas em relatórios Markdown dentro do diretório `docs/nodes/`. A arquitetura foi dividida no grupo para paralelizar o desenvolvimento:

1. **`get_context`**: *Deep Research* da empresa e do cargo usando `pydantic_ai`. Busca referências do mercado alinhadas ao portfólio da Poli Jr.
2. **`process_media_at_drive`**: Resgata o link do repositório/Drive do card do Pipedrive e processa qualquer mídia anexa, orquestrando AssemblyAI (áudio/vídeo) e Docling (PDFs).
3. **`enrich_notes`**: Um Agente Sintetizador (Gemini/Outro LLM) mescla as anotações do Pipedrive, o resultado da transcrição local (`pipeline.py`), e a pesquisa de mercado numa **Ata Enriquecida**.
4. **`mapeamento`**: Cruza a transcrição final contra uma Checklist de Qualificação técnica e identifica quais serviços da Poli Júnior suprem a dor relatada.
5. **`get_similar_propostas`**: Pipile de RAG baseada no `enriched_ata` final gerado para buscar as propostas mais valiosas de meses/anos anteriores no banco Vetorial.

---

## 🔄 Fluxo de Dados na Interface (Streamlit)

1. **Input:** O usuário busca o card via API do Pipedrive. O sistema recupera os metadados dinamicamente na página principal.
2. **Contexto Adicional:** Campo de texto para o vendedor adicionar *nuances* + upload direto de midia ou resgate pelo Pipedrive.
3. **Processamento:** O clique em *"Enriquecer Ata"* dispara o `pipeline.py` (upload temporário para MinIO e extração AssemblyAI/Docling) e engatilha o LangGraph payload.
4. **Output:** Visualização lado a lado da **Ata Enriquecida**, sugestões de portfólio Técnico e do RAG de **Propostas Similares**.
