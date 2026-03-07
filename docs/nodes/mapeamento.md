# Pipeline Node: `mapeamento`

## Objective
Map the extracted information against the Poli Júnior portfolio and check if the requisites for a project are met. The process involves checking the transcriptions, notes, and briefing for specific mapping criteria (e.g., Budget, Timeline, Technical Requirements).

## Inputs (from State)
- `notes` (list)
- `briefing` (str)
- `extracted_text` (str)
- `drive_transcriptions` (List[str])

## Expected Output
- `technical_requirements_mapped` (dict): Extracted answers to key mapping questions.
- `recommended_services` (List[str]): Matching Poli Júnior portfolio services.

## Suggested Technology Stack
- **Agent Orchestration**: `pydantic_ai`
- **Vector DB / Retrieval**: `chromadb` or `qdrant-client` (if the transcript is massive).
- **Embeddings**: `langchain-huggingface` or `openai`.

## Development Instructions

### If using Vectorization (For Long Transcripts)
1. Chunk the `transcriptions` and `notes` and embed them into an in-memory or persisted vector database (e.g., ChromaDB).
2. Define standard "Mapping Questions" for your sales process:
   - "Qual o problema técnico?"
   - "Qual o orçamento disponível?"
   - "Qual o prazo?"
3. Query the Vector DB for each question to retrieve the relevant chunks.

### Agent Evaluation
1. Pass the retrieved chunks (or the full transcript if context allows) to a `pydantic_ai` Agent.
2. Structure the agent to return a specific Pydantic schema:
   ```python
   class MappingResult(BaseModel):
       budget: str
       technical_problem: str
       timeline: str
       recommended_portfolio_services: list[str]
   ```
3. Use the agent to analyze the text and explicitly fill this schema. The system prompt should include standard descriptions of Poli Júnior's portfolio so the agent knows which services to recommend.

## Mock implementation pseudo-code:
```python
from pydantic import BaseModel
from pydantic_ai import Agent

class MapeamentoOutput(BaseModel):
    mapped_requisites: dict
    recommended_services: list[str]

mapeamento_agent = Agent("gemini-2.5-flash", result_type=MapeamentoOutput, system_prompt="You are a Technical Solutions Architect at Poli Junior...")

async def mapeamento(state: PipelineState):
    # (Optional) Vector retrieve chunks for specific questions here.
    query = f"Based on these transcripts: {state['drive_transcriptions']}, what is the mapped technical need?"
    
    result = await mapeamento_agent.run(query)
    
    return {
        "technical_requirements_mapped": result.data.mapped_requisites,
        "recommended_services": result.data.recommended_services
    }
```
