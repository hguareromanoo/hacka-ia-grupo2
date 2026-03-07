# Pipeline Node: `get_context`

## Objective
Perform **Deep Research** to fetch contextual data from the internet about the prospect's position, the company, and the industry. The output should be framed specifically to help Poli Júnior (an engineering junior enterprise) understand how to approach the client based on our portfolio.

## Inputs (from State)
- `org_name` (str)
- `org_setor` (str)
- `person_name` (str)
- `person_position` (str)

## Expected Output
- `company_context` (str): A well-structured summary or context briefing.

## Suggested Technology Stack
- **Agent Orchestration/Definition**: `pydantic_ai`
- **Search API**: `tavily-python` (excellent for deep research patterns) or `langchain_community.utilities.GoogleSerperAPIWrapper`.

## Development Instructions
1. **Define the Pydantic AI Agent**:
   Create an agent using `@agent` or `Agent(model='gemini-2.5-flash', ...)` that takes a specific instruction set: "You are a specialized business researcher for Poli Júnior."
2. **Assign Tool/Capability**:
   Create a tool for the agent that allows it to execute a web search. When the node executes, the agent will dynamically query the Web for:
   - What the `org_name` does.
   - What challenges exactly `org_setor` is facing recently.
   - What the typical responsibilities/pain points of `person_position` are.
3. **Prompting Detail**:
   Ensure the agent is instructed to format the output as clear Markdown highlighting *Key Insights*, *Industry Trends*, and *Potential Angles for Poli Júnior*.

## Mock implementation pseudo-code:
```python
from pydantic_ai import Agent

research_agent = Agent("gemini-2.5-flash", system_prompt="You are a researcher for Poli Júnior...")

async def get_context(state: PipelineState):
    prompt = f"Research {state['org_name']} in sector {state['org_setor']} with contact {state['person_name']} ({state['person_position']})."
    result = await research_agent.run(prompt)
    return {"company_context": result.data}
```
