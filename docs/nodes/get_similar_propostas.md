# Pipeline Node: `get_similar_propostas`

## Objective
Implement a Retrieval-Augmented Generation (RAG) pipeline to fetch the most relevant, successful past proposals (propostas) based on the newly created `enriched_ata` and mapped requirements.

## Inputs (from State)
- `enriched_ata` (str)
- `technical_requirements_mapped` (dict)
- `recommended_services` (List[str])
- `org_setor` (str)
- `person_position` (str)
- `briefing` (str)

## Expected Output
- `similar_proposals` (List[dict]): Information, URLs, and summaries of past matched proposals.

## Suggested Technology Stack
- **Vector DB**: `qdrant-client`, `chromadb`, or `pinecone`. 
- **Embeddings**: `langchain-huggingface` (e.g., standard BGE or MiniLM models) or `OpenAIEmbeddings`.
- **Agents**: `pydantic_ai` (to refine the search or summarize results).

## Development Instructions
1. **Index Population (Prerequisite)**:
   The team must ensure there is a script that ingests past PDF/Docx proposals into the Vector Database (ideally chunked by sections: Problem, Solution, Pricing). This can be a separate standalone script using `docling` and `chromadb`.
2. **Query Generation**:
   Within the LangGraph node, generate a search embedding query based on the `enriched_ata` summary + `recommended_services`.
3. **Retrieval**:
   Query the Vector DB for the Top-K (e.g., K=3) most similar past proposals.
4. **Synthesis**:
   Optionally, pass the retrieved proposals and the current `enriched_ata` to a `pydantic_ai` agent and ask: "Why are these past proposals relevant to the current deal?" to generate a quick blurb for the salesperson.

## Mock implementation pseudo-code:
```python
# Assuming a pre-populated vector_store is available
def get_similar_propostas(state: PipelineState):
    # 1. Formulate search string
    search_query = f"{state['org_setor']} - {', '.join(state['recommended_services'])} - {state['briefing']}"
    
    # 2. Retrieve similar documents embeddings
    # docs = vector_store.similarity_search(search_query, k=3)
    
    # Mock return
    similar_proposals = [
        {"title": "Projeto Poli - Indústria X", "relevance_score": 0.92, "link": "https://drive..."}
    ]
    
    return {"similar_proposals": similar_proposals}
```
