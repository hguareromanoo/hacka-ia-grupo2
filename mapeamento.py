"""
Pipeline Node: mapeamento
Objetivo: Mapear informações extraídas contra o portfólio da Poli Júnior,
verificar requisitos de projetos e recomendar serviços adequados.

Dependências:
    pip install pydantic-ai chromadb
    setx GEMINI_API_KEY "sua-chave-aqui"   (já feito)
"""

import asyncio
import os
from typing import Any, Optional

from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider


# --------------------------------------------------------------------------- #
# Configuração do modelo
# A lib lê GOOGLE_API_KEY automaticamente, mas como sua variável se chama
# GEMINI_API_KEY, passamos explicitamente via GoogleProvider.
# --------------------------------------------------------------------------- #

def _make_model() -> GoogleModel:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "Variável GEMINI_API_KEY não encontrada. "
            "Rode: setx GEMINI_API_KEY 'sua-chave' e reabra o terminal."
        )
    provider = GoogleProvider(api_key=api_key)
    return GoogleModel("gemini-2.5-flash", provider=provider)


# --------------------------------------------------------------------------- #
# Schemas de saída (Pydantic)
# --------------------------------------------------------------------------- #

class RequisitosMapeados(BaseModel):
    problema_tecnico: str = Field(
        description="Descrição clara do problema ou necessidade técnica do cliente."
    )
    orcamento: str = Field(
        description="Orçamento disponível ou faixa estimada. 'Não informado' se ausente."
    )
    prazo: str = Field(
        description="Prazo desejado para entrega. 'Não informado' se ausente."
    )
    setor_empresa: str = Field(
        description="Setor/segmento de mercado da empresa cliente."
    )
    tech_stack_atual: str = Field(
        description="Tecnologias e ferramentas já utilizadas pelo cliente."
    )
    volume_dados: str = Field(
        description="Volume ou complexidade dos dados. 'Não informado' se ausente."
    )
    maturidade_dados: str = Field(
        description="Maturidade analítica da empresa: básico / intermediário / avançado."
    )
    ja_mapeado: list[str] = Field(
        default_factory=list,
        description="Itens de qualificação confirmados na conversa."
    )
    pontos_atencao: list[str] = Field(
        default_factory=list,
        description="Lacunas ou informações ausentes que o vendedor deve investigar."
    )


class MapeamentoOutput(BaseModel):
    requisitos_mapeados: RequisitosMapeados
    servicos_recomendados: list[str] = Field(
        description="Serviços do portfólio da Poli Júnior recomendados para este cliente."
    )
    justificativa_recomendacao: str = Field(
        description="Explicação técnica de por que esses serviços foram recomendados."
    )
    score_qualificacao: int = Field(
        ge=0, le=10,
        description="Score 0-10 indicando quão bem qualificada está a oportunidade."
    )
    proximo_passo_sugerido: str = Field(
        description="Ação concreta recomendada para o vendedor."
    )


# --------------------------------------------------------------------------- #
# System prompt com portfólio da Poli Júnior
# --------------------------------------------------------------------------- #

SYSTEM_PROMPT = """
Você é um Arquiteto de Soluções Técnicas da Poli Júnior, empresa júnior de
Engenharia de Computação especializada em Dados e Inteligência Artificial.

## Portfólio de Serviços da Poli Júnior

### 1. Engenharia de Dados
- Pipelines ETL/ELT (Airflow, dbt, Spark)
- Data Warehousing e modelagem dimensional (BigQuery, Redshift, Snowflake)
- Ingestão em tempo real (Kafka, Kinesis)
- Integração de fontes heterogêneas (APIs, bancos relacionais, flat files)
- Quando aplicar: cliente com dados dispersos, sem centralização ou pipeline confiável.

### 2. Análise de Dados & Business Intelligence
- Dashboards interativos (Power BI, Looker, Metabase)
- Análises exploratórias e relatórios automatizados
- KPIs e OKRs baseados em dados
- Quando aplicar: cliente precisa de visibilidade operacional ou estratégica.

### 3. Machine Learning & Modelagem Preditiva
- Modelos de classificação, regressão e clustering
- Previsão de demanda, churn, LTV
- Detecção de anomalias e fraudes
- Quando aplicar: cliente quer prever comportamentos ou automatizar decisões.

### 4. Inteligência Artificial Aplicada (GenAI & LLMs)
- Chatbots e assistentes com RAG (LangChain, LlamaIndex)
- Automação de documentos com LLMs (resumo, extração, classificação)
- Fine-tuning de modelos para domínio específico
- Agentes autônomos para fluxos de trabalho
- Quando aplicar: cliente lida com texto/documentos ou quer automação inteligente.

### 5. Ciência de Dados para Negócios
- Segmentação de clientes (RFM, K-Means)
- Análise de cohort e funil
- Otimização de preços e mix de produtos
- Experimentos A/B e inferência causal
- Quando aplicar: cliente quer decisões de negócio orientadas a dados.

### 6. Qualidade & Governança de Dados
- Catalogação e dicionário de dados (OpenMetadata, DataHub)
- Políticas de qualidade (Great Expectations, Soda)
- LGPD / compliance de dados
- Quando aplicar: cliente tem dívida técnica em dados ou preocupações regulatórias.

## Checklist de Qualificação
Um projeto bem qualificado tem todos estes itens mapeados:
- Problema técnico claro e específico
- Orçamento disponível ou faixa aceitável
- Prazo definido ou estimado
- Decisor identificado
- Tech stack atual conhecida
- Volume/complexidade dos dados estimada
- Setor e contexto da empresa compreendidos

## Instruções
1. Analise TODA a transcrição e briefing fornecidos.
2. Extraia as informações de qualificação, marcando o que está presente e ausente.
3. Recomende serviços do portfólio de forma específica e técnica.
4. Aponte lacunas de forma acionável para o vendedor.
5. Calcule o score de qualificação (1 ponto por item do checklist preenchido).
"""


# --------------------------------------------------------------------------- #
# Instância do agente (criada uma vez, reutilizada entre chamadas)
# --------------------------------------------------------------------------- #

_agent = Agent(
    _make_model(),
    output_type=MapeamentoOutput,
    system_prompt=SYSTEM_PROMPT,
)


# --------------------------------------------------------------------------- #
# Vetorização para transcrições longas (ChromaDB em memória)
# --------------------------------------------------------------------------- #

def _chunk_text(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i : i + chunk_size]))
        i += chunk_size - overlap
    return chunks


def _build_context(
    transcriptions: list[str],
    notes: list[str],
    briefing: str,
    max_chars: int = 8000,
) -> str:
    """
    Para textos curtos: concatena diretamente.
    Para textos longos: usa ChromaDB em memória para recuperar os chunks
    mais relevantes às perguntas de qualificação.
    """
    all_text = " ".join(transcriptions) + " " + " ".join(notes) + " " + briefing
    chunks = _chunk_text(all_text)

    # Texto curto: retorna direto
    if len(chunks) <= 5:
        parts = []
        if briefing:
            parts.append(f"## Briefing do Vendedor\n{briefing}")
        if notes:
            parts.append("## Notas\n" + "\n".join(notes))
        if transcriptions:
            parts.append("## Transcrições\n" + "\n---\n".join(transcriptions))
        full = "\n\n".join(parts)
        return full[:max_chars]

    # Texto longo: vetoriza e recupera por relevância
    try:
        import chromadb
        from chromadb.utils import embedding_functions

        questions = [
            "Qual é o problema técnico ou necessidade de dados do cliente?",
            "Qual é o orçamento disponível para o projeto?",
            "Qual é o prazo desejado pelo cliente?",
            "Quais tecnologias o cliente já utiliza?",
            "Qual é o volume ou complexidade dos dados?",
            "Qual é o setor de atuação da empresa?",
            "Qual é o nível de maturidade de dados da empresa?",
        ]

        ef = embedding_functions.DefaultEmbeddingFunction()
        client = chromadb.Client()
        collection = client.get_or_create_collection(
            name="mapeamento_temp", embedding_function=ef
        )
        collection.add(
            documents=chunks,
            ids=[f"c{i}" for i in range(len(chunks))],
        )

        retrieved: set[str] = set()
        for q in questions:
            results = collection.query(query_texts=[q], n_results=3)
            for doc_list in results["documents"]:
                retrieved.update(doc_list)

        client.delete_collection("mapeamento_temp")
        return "\n\n---\n\n".join(retrieved)

    except ImportError:
        # ChromaDB não instalado: trunca e retorna
        return all_text[:max_chars]


# --------------------------------------------------------------------------- #
# Estado do Pipeline
# --------------------------------------------------------------------------- #

class PipelineState(BaseModel):
    # Inputs
    notes: list[str] = Field(default_factory=list)
    briefing: str = ""
    extracted_text: str = ""
    drive_transcriptions: list[str] = Field(default_factory=list)

    # Outputs (preenchidos pelo nó mapeamento)
    technical_requirements_mapped: dict[str, Any] = Field(default_factory=dict)
    recommended_services: list[str] = Field(default_factory=list)
    mapeamento_completo: Optional[MapeamentoOutput] = None


# --------------------------------------------------------------------------- #
# Nó principal
# --------------------------------------------------------------------------- #

async def mapeamento(state: PipelineState) -> dict[str, Any]:
    """
    Nó de mapeamento do pipeline. Retorna dict de atualização do estado.
    """
    contexto = _build_context(
        transcriptions=state.drive_transcriptions,
        notes=state.notes,
        briefing=state.briefing,
    )

    query = f"""
Analise o material abaixo e preencha o schema de mapeamento completo.

{contexto}

## Texto Adicional Extraído
{state.extracted_text[:2000] or "Não disponível."}

Com base nessas informações:
- Extraia todos os requisitos técnicos e de negócio.
- Recomende os serviços do portfólio da Poli Júnior mais adequados.
- Aponte lacunas de qualificação e sugira o próximo passo para o vendedor.
"""

    result = await _agent.run(query)
    output: MapeamentoOutput = result.output

    return {
        "technical_requirements_mapped": output.requisitos_mapeados.model_dump(),
        "recommended_services": output.servicos_recomendados,
        "mapeamento_completo": output,
    }


# --------------------------------------------------------------------------- #
# Utilitário: formata saída para o Streamlit
# --------------------------------------------------------------------------- #

def formata_para_ui(output: MapeamentoOutput) -> dict[str, Any]:
    req = output.requisitos_mapeados
    return {
        "🎯 Score de Qualificação": f"{output.score_qualificacao}/10",
        "🔍 Problema Técnico": req.problema_tecnico,
        "💰 Orçamento": req.orcamento,
        "📅 Prazo": req.prazo,
        "🏭 Setor": req.setor_empresa,
        "⚙️ Tech Stack Atual": req.tech_stack_atual,
        "📊 Volume de Dados": req.volume_dados,
        "📈 Maturidade de Dados": req.maturidade_dados,
        "✅ Já Mapeado": req.ja_mapeado,
        "⚠️ Pontos de Atenção": req.pontos_atencao,
        "🛠️ Serviços Recomendados": output.servicos_recomendados,
        "💡 Justificativa": output.justificativa_recomendacao,
        "➡️ Próximo Passo": output.proximo_passo_sugerido,
    }


# --------------------------------------------------------------------------- #
# Demo local
# --------------------------------------------------------------------------- #

async def _demo():
    estado = PipelineState(
        briefing=(
            "Cliente é uma rede de varejo com 200 lojas. Dados de vendas espalhados "
            "em planilhas Excel e um ERP legado. Gerente de TI quer consolidar "
            "relatórios mensais e prever estoque."
        ),
        notes=[
            "Cliente usa Oracle como banco principal.",
            "Time de dados tem apenas 1 analista.",
            "Budget aprovado de R$ 80k para o semestre.",
        ],
        drive_transcriptions=[
            """
            Entrevistador: Qual é o maior desafio de dados hoje?
            Cliente: Cada loja manda planilha diferente, passamos dias consolidando.
            Queremos algo automático. Vi falar de Power BI mas acho que o problema
            é antes disso — precisamos organizar os dados primeiro. Usamos Oracle,
            Excel e um sistema legado dos anos 90 que exporta CSV.
            Entrevistador: Prazo?
            Cliente: Precisamos de algo funcionando antes do Q3, uns 4 meses.
            """
        ],
    )

    print("🔄 Executando nó de mapeamento...\n")
    resultado = await mapeamento(estado)
    estado_atualizado = estado.model_copy(update=resultado)
    ui = formata_para_ui(estado_atualizado.mapeamento_completo)

    print("=" * 60)
    print("📋 RESULTADO DO MAPEAMENTO")
    print("=" * 60)
    for chave, valor in ui.items():
        print(f"\n{chave}:")
        if isinstance(valor, list):
            for item in valor:
                print(f"  • {item}")
        else:
            print(f"  {valor}")


if __name__ == "__main__":
    asyncio.run(_demo())