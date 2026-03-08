from typing import TypedDict, List, Optional
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()
from node_get_context import get_context
from node_process_media_at_drive import process_media_at_drive

# ==========================================
# 1. State Definition
# ==========================================
class PipelineState(TypedDict):
    # --- Input Payload from Frontend ---
    org_name: str
    org_setor: str
    person_name: str
    owner_name: str
    person_position: str
    drive_link: str
    briefing: str
    notes: list
    uploaded_file_name: Optional[str]
    extracted_text: str
    is_manual_transcription: bool

    # --- Intermediate Processing Outputs ---
    company_context: str
    drive_transcriptions: List[str]
    
    # --- Enrichment and Mapping ---
    enriched_ata: str
    technical_requirements_mapped: dict  # Or string depending on Pydantic schema
    recommended_services: List[str]      # From mapeamento
    
    # --- Retrieval ---
    similar_proposals: List[dict]        # Links and context of similar past proposals

    # --- Final Output ---
    final_response: dict


# ==========================================
# 2. Node Definitions (Skeletons)
# ==========================================

from node_enriched import enrich_notes as real_enrich_notes

# ==========================================
# 2. Node Definitions (Skeletons)
# ==========================================

from node_get_context import get_context

def enrich_notes(state: PipelineState) -> dict:
    """
    Augment notes with the transcription and context from company, briefing from the rep.
    Response in a template of enriched ata.
    """
    print("-> [enrich_notes] Augmenting notes with context & transcriptions...")
    return real_enrich_notes(state)


def mapeamento(state: PipelineState) -> dict:
    """
    Map the matching portfolium of the card/deal. Check if the requisites of 
    technical mapping are in the transcription/notes_data, etc.
    Idea: use vectorization in the transcription and make queries for each mapping question.
    """
    print("-> [mapeamento] Evaluating requisites and portfolio matching...")
    
    # Mocked results for now
    mapped_reqs = {
        "budget": "Unknown", 
        "timeline": "Urgent",
        "pain_points": ["Sistema legado travando", "Falta de escalabilidade para Black Friday"]
    }
    services = [
        {"title": "Pipeline de Dados Escalável", "desc": "Construção de infraestrutura em nuvem na AWS."},
        {"title": "Automação RPA", "desc": "Scripts para substituir trabalho manual nas planilhas."}
    ]
    
    return {
        "technical_requirements_mapped": mapped_reqs,
        "recommended_services": services
    }


def get_similar_propostas(state: PipelineState) -> dict:
    """
    RAG pipeline to get the most relevant propostas.
    """
    print("-> [get_similar_propostas] Searching vector DB for similar deals...")
    
    # Mocked propostas for now
    propostas = [
        {
            "title": "Projeto Alpha - Logística Eficiente", 
            "portfoliums": "Engenharia de Dados",
            "problem": "Sistemas travando durante picos de vendas.",
            "solution": "Datalake e processamento em lote diário, retirando carga do ERP.",
            "dimensioning": "3 meses, 4 consultores.",
            "link": "https://api.minio.localhost/propostas/projeto_alpha.pdf"
        },
        {
            "title": "Acelerador de Roteamento Beta", 
            "portfoliums": "Ciência de Dados, BI",
            "problem": "Falta de visibilidade na última milha.",
            "solution": "Dashboards em tempo real integrados com modelo de otimização heurística.",
            "dimensioning": "2 meses, 2 consultores.",
            "link": "https://api.minio.localhost/propostas/acelerador_beta.pdf"
        }
    ]
    
    return {"similar_proposals": propostas}


def format_response(state: PipelineState) -> dict:
    """Formats the LangGraph State into the final payload consumed by the frontend."""
    return {
        "final_response": {
            "enriched_ata": state.get("enriched_ata", ""),
            "mapeamento": state.get("technical_requirements_mapped", {}),
            "recommended_services": state.get("recommended_services", []),
            "similar_proposals": state.get("similar_proposals", []),
        }
    }


# ==========================================
# 3. Graph Definition & Compilation
# ==========================================

def build_graph():
    workflow = StateGraph(PipelineState)

    # Add Nodes
    workflow.add_node("get_context", get_context)
    workflow.add_node("process_media_at_drive", process_media_at_drive)
    workflow.add_node("enrich_notes", enrich_notes)
    workflow.add_node("mapeamento", mapeamento)
    workflow.add_node("get_similar_propostas", get_similar_propostas)
    workflow.add_node("format_response", format_response)

    # Add Edges (Following the requested workflow)
    # 1. payload -> [get_context, process_media_at_drive] (Parallel branches)
    workflow.add_edge(START, "get_context")
    workflow.add_edge(START, "process_media_at_drive")

    # 2. They sync into the enrichment phase.
    # We must explicitly route them to the next nodes. 
    # LangGraph waits for parallel nodes to finish before moving to nodes that list them as upstream if configured this way,
    # or we can sequentialize them if easier for the mockup.
    # To properly run parallel out into parallel branches:
    workflow.add_edge("get_context", "enrich_notes")
    workflow.add_edge("get_context", "mapeamento")
    
    workflow.add_edge("process_media_at_drive", "enrich_notes")
    workflow.add_edge("process_media_at_drive", "mapeamento")

    # 3. Enrichment and Mapeamento -> get_similar_propostas
    workflow.add_edge("enrich_notes", "get_similar_propostas")
    workflow.add_edge("mapeamento", "get_similar_propostas")

    # 4. Finish
    workflow.add_edge("get_similar_propostas", "format_response")
    workflow.add_edge("format_response", END)

    # Compile
    return workflow.compile()


# ==========================================
# Execution Example
# ==========================================
# if __name__ == "__main__":
#     app = build_graph()
    
#     # Mocking a payload from the frontend
#     initial_payload = {
#         "org_name": "Tech Corp",
#         "org_setor": "Information Technology",
#         "person_name": "John Doe",
#         "owner_name": "Sales Rep A",
#         "person_position": "CTO",
#         "drive_link": "https://drive.google.com/...",
#         "briefing": "Looking for complete rewrite of their system.",
#         "notes": ["Mentioned budget constraints initially."],
#         "uploaded_file_name": "briefing_audio.mp3",
#         "extracted_text": "We want to scale."
#     }

#     print("--- Starting Pipeline ---")
#     final_state = app.invoke(initial_payload)
#     print("\n--- Pipeline Finished. Final State (Partial Check) ---")
#     print(final_state["final_response"])

import asyncio

async def main():
    app = build_graph()
    
    # Mocking a payload from the frontend
    initial_payload = {
        "org_name": "Loggi",
        "org_setor": "Logística e Entrega de Encomendas",
        "person_name": "João Silva",
        "owner_name": "Vendedor da Poli",
        "person_position": "Diretor de Operações (COO)",
        "drive_link": "https://drive.google.com/drive/folders/1vycVHSpOhbHvcxWuWesHeCG4ablmmV0n?usp=sharing",
        "briefing": "O cliente precisa de ajuda com otimização de rotas.",
        "notes": ["O João reclamou do sistema legado na última call."],
        "uploaded_file_name": "briefing_audio.mp3",
        "extracted_text": "Queremos escalar para a Black Friday mas as planilhas estão travando."
    }

    print("--- Starting Pipeline ---")
    # Aqui está o segredo: usar ainvoke para suportar o seu nó assíncrono
    final_state = await app.ainvoke(initial_payload) 
    
    print("\n--- Pipeline Finished. Final State (Partial Check) ---")
    print(final_state["final_response"])

if __name__ == "__main__":
    asyncio.run(main())