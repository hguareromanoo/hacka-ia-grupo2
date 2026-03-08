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
    recommended_services: List[dict]      # From mapeamento
    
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


async def mapeamento(state: PipelineState) -> dict:
    from mapeamento import mapeamento as real_mapeamento, PipelineState as MapeamentoState
    print("-> [mapeamento] Evaluating requisites and portfolio matching...")
    
    notes_list = state.get("notes", [])
    str_notes = [n.get("content", "") for n in notes_list if isinstance(n, dict)] if notes_list else []
    
    map_state = MapeamentoState(
        briefing=state.get("briefing", ""),
        notes=str_notes,
        extracted_text=state.get("extracted_text", ""),
        drive_transcriptions=state.get("drive_transcriptions", [])
    )
    
    result = await real_mapeamento(map_state)
    
    return {
        "technical_requirements_mapped": result["technical_requirements_mapped"],
        "recommended_services": result["recommended_services"]
    }


async def get_similar_propostas(state: PipelineState) -> dict:
    from get_similar_propostas import indexar_reuniao_atual, buscar_na_reuniao, buscar_propostas_similares
    print("-> [get_similar_propostas] Searching vector DB for similar deals...")
    
    notes_list = state.get("notes", [])
    str_notes = [n.get("content", "") for n in notes_list if isinstance(n, dict)] if notes_list else []
    
    # Garantir que textos estejam disponíveis
    todas_transcricoes = state.get("drive_transcriptions", [])
    if state.get("extracted_text"):
        todas_transcricoes.append(state.get("extracted_text", ""))
        
    indexar_reuniao_atual(
        transcricoes=todas_transcricoes,
        notes=str_notes,
        briefing=state.get("briefing", "")
    )
    
    # Busca um trecho relevante da reunião usando o próprio briefing como base,
    # se não houver briefing, usaremos uma query genérica
    query = state.get("briefing", "") or "desafio em dados e integrações"
    trecho_relevante = buscar_na_reuniao(query)
    
    propostas = buscar_propostas_similares(trecho_relevante, top_k=3)
    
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