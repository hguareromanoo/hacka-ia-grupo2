# Pipeline Node: `enrich_notes`

## Objective
Augment the original CRM notes with the raw transcriptions (from uploaded files and Drive files), the context gathered from the company, and the briefing provided by the sales rep. The output must follow a specialized *Enriched Ata* template.

## Inputs (from State)
- `notes` (list[dict]): Original CRM notes.
- `extracted_text` (str): From the directly uploaded file (Streamlit).
- `drive_transcriptions` (List[str]): Extracted texts from the Drive link processing.
- `company_context` (str): Deep research context from the `get_context` node.
- `briefing` (str): Briefing/nuances from the vendor.

## Expected Output
- `enriched_ata` (str): A well-structured Markdown document representing the enriched meeting minutes.

## Suggested Technology Stack
- **Agent Framework/Definition**: `pydantic_ai`
- **Model**: `gemini-2.5-pro` (or similar high-context window model since it will synthesize many transcripts).

## Development Instructions
1. **Define Output Schema**:
   In `pydantic_ai`, define the requested structure you want the LLM to output (e.g., using a Pydantic Model `EnrichedAtaModel` with fields like `summary`, `pain_points`, `action_items`, `next_steps`). Alternatively, simply ask for a formatted Markdown string if you strictly want presentation text.
   
2. **Context Compilation**:
   Combine the CRM notes, transcriptions, and contextual data into one massive prompt payload. E.g.:
   ```text
   <CRM_NOTES>...</CRM_NOTES>
   <TRANSCRIPTIONS>...</TRANSCRIPTIONS>
   <RESEARCH_CONTEXT>...</RESEARCH_CONTEXT>
   <BRIEFING>...</BRIEFING>
   ```
   
3. **Prompt the Agent**:
   Instruct the `pydantic_ai` agent: "You are an executive assistant for Poli Júnior. Synthesize the provided meeting materials, transcriptions, and context into a polished 'Ata' (Meeting Minutes) document following [THIS TEMPLATE]."

## Mock implementation pseudo-code:
```python
from pydantic_ai import Agent

enrichment_agent = Agent("gemini-2.5-pro", system_prompt="Synthesize the following meeting notes and research context into an Enriched Ata...")

async def enrich_notes(state: PipelineState):
    payload = f"Context: {state['company_context']}\nNotes: {state['notes']}..."
    result = await enrichment_agent.run(payload)
    return {"enriched_ata": result.data}
```
