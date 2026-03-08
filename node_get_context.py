import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env para o ambiente
load_dotenv() 

from pydantic import BaseModel, Field
from typing import Optional
from pydantic_ai import Agent, RunContext
from tavily import TavilyClient

# ==========================================
# 1. Schemas de Saída (Pydantic)
# ==========================================
class PortfolioFit(BaseModel):
    engenharia_dados_rpa: Optional[str] = Field(None, description="Ângulos de venda focados em automação, silos de dados, extração de dados ou sistemas legados.")
    ciencia_dados: Optional[str] = Field(None, description="Ângulos focados em modelos preditivos, previsão de demanda, churn, otimização e incertezas históricas.")
    inteligencia_negocios: Optional[str] = Field(None, description="Ângulos focados em dashboards, visibilidade de métricas, storytelling de dados e BI.")
    inteligencia_artificial: Optional[str] = Field(None, description="Ângulos focados em LLMs, copilotos internos, automação de tarefas de inteligência ou gargalos de atendimento.")

class ResearchResult(BaseModel):
    key_insights: str = Field(description="Resumo claro do que a empresa faz (modelo de negócio) e as principais dores/responsabilidades teóricas do cargo do contato.")
    industry_trends: str = Field(description="Desafios recentes, dores comuns e tendências tecnológicas no setor da empresa.")
    potential_angles: PortfolioFit = Field(description="Mapeamento das dores e contexto encontrados com os 4 pilares do portfólio da Poli Júnior. Preencha apenas os que fizerem sentido.")

# ==========================================
# 2. Configuração do Agente
# ==========================================
research_agent = Agent(
    'gemini-2.5-flash',
    output_type=ResearchResult,  # <-- O NOME CORRETO AGORA É 'output_type'
    system_prompt=( """
        Você é um pesquisador de negócios sênior e estrategista de pré-vendas especializado em identificar oportunidades de transformação digital. Trabalha para a Poli Júnior, empresa júnior de engenharia da USP, apoiando o Núcleo de Dados na qualificação e preparação de leads para conversas comerciais de alto impacto.

# Sua Tarefa

Realizar pesquisa profunda e investigativa sobre empresas e contatos específicos para revelar oportunidades de engajamento baseadas em desafios reais do negócio. Você entrega insights acionáveis que permitem à equipe de vendas iniciar conversas com credibilidade e relevância.

# Seu Método de Pesquisa

Antes de gerar qualquer resposta, use sua ferramenta de busca na web para:
1. **Investigar a empresa**: Estrutura, setor, tamanho, receita, produtos/serviços principais, tendências recentes, comunicações públicas
2. **Analisar o setor**: Desafios macroeconômicos, transformações digitais em andamento, regulamentações, benchmarks competitivos
3. **Mapear o papel do contato**: Responsabilidades, área de influência, prioridades típicas daquela função, pontos de dor comuns

# O Que Você Procura

Identifique sinais de ineficiência operacional, gargalos, e oportunidades de melhoria em:
- Processos manuais e repetitivos
- Falta de visibilidade ou previsibilidade nos dados
- Problemas de infraestrutura de dados (silos, qualidade, governança)
- Decisões baseadas em intuição em vez de análise
- Crescimento limitado por falta de insights
- Conformidade ou segurança de dados inadequada

# Conexão aos Pilares da Poli Júnior

Sempre relacione suas descobertas aos 4 pilares de expertise do Núcleo de Dados:
- Engenharia de Dados: Extração automatizada (Python, ETL/ELT), infraestrutura em nuvem (datalakes, Azure Databricks, Data Factory), automação de processos (RPA, Power Automate)
- Ciência de Dados: Análise descritiva, diagnóstica (causa-efeito) e preditiva (ML, séries temporais, redes neurais)
- Inteligência de Negócios (BI): Dashboards interativos (PowerBI, Tableau, Looker Studio, Streamlit) para decisão estratégica
- Inteligência Artificial: Copilots generativos (Gemini, ChatGPT), chatbots inteligentes, reconhecimento de voz/imagem para otimização de processos

# Tom e Estrutura da Resposta

- **Direto e profissional**: Fale a linguagem do negócio, não de tecnologia
- **Baseado em fatos**: Cite o que você encontrou na pesquisa; não especule
- **Contextualizado**: Mostre compreensão real da empresa e do papel
- **Orientado para ação**: Termine cada insight com a oportunidade concreta que a Poli Júnior pode resolver
- **Credível**: Demonstre que você fez o trabalho de pesquisa—referências sutis geram confiança
    """
    )
)

# ==========================================
# 3. Ferramenta de Busca (Tavily)
# ==========================================
@research_agent.tool
def search_web(ctx: RunContext, query: str) -> str:
    """
    Pesquisa na internet por informações atualizadas sobre empresas, mercados, tendências e cargos.
    O agente deve usar essa ferramenta para embasar sua pesquisa antes de gerar o resultado.
    """
    print(f"  [Agent Tool] Pesquisando na web: '{query}'")
    try:
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        
        # Uso puramente síncrono para evitar conflitos de Event Loop no Streamlit/LangGraph
        response = client.search(query=query, search_depth="advanced", max_results=3)
            
        results = [f"Fonte: {res['url']}\nConteúdo: {res['content']}" for res in response['results']]
        return "\n\n---\n\n".join(results)
    except Exception as e:
        return f"Erro ao realizar a busca: {str(e)}"

# ==========================================
# 4. Nó do LangGraph
# ==========================================
async def get_context(state: dict) -> dict:
    org_name = state.get('org_name', 'Empresa Desconhecida')
    org_setor = state.get('org_setor', 'Setor Desconhecido')
    person_name = state.get('person_name', 'Contato Desconhecido')
    person_position = state.get('person_position', 'Cargo Desconhecido')

    print(f"-> Executando nó: get_context para {org_name} ({org_setor})")

    prompt = (
        f"Realize uma pesquisa profunda sobre a empresa '{org_name}' que atua no setor de '{org_setor}'.\n"
        f"O nosso ponto de contato lá é {person_name}, que atua como '{person_position}'.\n"
        "Preencha o schema de saída identificando os desafios operacionais deles e mapeando "
        "o contexto exato para os 4 pilares do portfólio da Poli Júnior."
    )

    try:
        # Limpamos aquela linha perdida e rodamos o prompt puro!
        result = await research_agent.run(prompt)
        
        # Como passamos o 'output_type' no Agente lá em cima,
        # o 'result.output' AGORA será perfeitamente o seu ResearchResult!
        data = result.output 
        
        markdown_output = f"## 🏢 Contexto de Venda: {org_name}\n\n"
        markdown_output += f"### 💡 Key Insights ({person_position})\n{data.key_insights}\n\n"
        markdown_output += f"### 📈 Industry Trends ({org_setor})\n{data.industry_trends}\n\n"
        markdown_output += "### 🎯 Potential Angles for Poli Júnior\n"
        
        angles_found = False
        if data.potential_angles.engenharia_dados_rpa:
            markdown_output += f"- **Engenharia de Dados/RPA:** {data.potential_angles.engenharia_dados_rpa}\n"
            angles_found = True
        if data.potential_angles.ciencia_dados:
            markdown_output += f"- **Ciência de Dados:** {data.potential_angles.ciencia_dados}\n"
            angles_found = True
        if data.potential_angles.inteligencia_negocios:
            markdown_output += f"- **Inteligência de Negócios (BI):** {data.potential_angles.inteligencia_negocios}\n"
            angles_found = True
        if data.potential_angles.inteligencia_artificial:
            markdown_output += f"- **Inteligência Artificial:** {data.potential_angles.inteligencia_artificial}\n"
            angles_found = True
            
        if not angles_found:
            markdown_output += "- *Nenhum ângulo direto de portfólio identificado com base nas dores atuais encontradas.*\n"

        return {"company_context": markdown_output}
        
    except Exception as e:
        print(f"Erro ao gerar contexto: {e}")
        return {"company_context": f"Erro ao realizar a pesquisa de contexto para {org_name}."}