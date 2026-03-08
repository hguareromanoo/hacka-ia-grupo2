"""
Pipeline Node: mapeamento
Objetivo: Mapear informações extraídas contra o portfólio da Poli Júnior,
verificar requisitos de projetos e recomendar serviços adequados.

Dependências:
    pip install pydantic-ai chromadb
    setx GEMINI_API_KEY "sua-chave-aqui"   (já feito)
"""

import asyncio
import json
import os
from pathlib import Path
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
    aspectos_tecnicos_nao_mapeados: list[str] = Field(
        default_factory=list,
        description="Aspectos técnicos obrigatórios para as soluções recomendadas que NÃO foram cobertos na transcrição (baseado no Portfólio)."
    )
    pontos_atencao: list[str] = Field(
        default_factory=list,
        description="Outras lacunas ou informações ausentes que o vendedor deve investigar."
    )


class ServicoRecomendado(BaseModel):
    title: str = Field(description="Nome do serviço recomendado do portfólio.")
    desc: str = Field(description="Explicação técnica/justificativa curta de por que o serviço foi recomendado para o contexto do cliente.")


class MapeamentoOutput(BaseModel):
    requisitos_mapeados: RequisitosMapeados
    servicos_recomendados: list[ServicoRecomendado] = Field(
        description="Serviços do portfólio da Poli Júnior recomendados para este cliente."
    )
    justificativa_recomendacao: str = Field(
        description="Explicação geral e técnica de por que esses serviços foram recomendados."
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

def _load_portfolio() -> str:
    path = Path("outros/o_que_mapear.json")
    if not path.exists():
        return "Dicionário de portfólio não encontrado."
    
    data = json.loads(path.read_text(encoding="utf-8"))
    solucoes = data.get("guia_tecnico_solucoes_ndados_poli_junior", {}).get("solucoes", {})
    
    portfolio_text = "## Portfólio de Serviços e Requisitos Técnicos Mínimos\n"
    for chave, solucao in solucoes.items():
        portfolio_text += f"\n### {solucao.get('nome', chave)}\n"
        portfolio_text += f"- **Definição**: {solucao.get('definicao', '')}\n"
        portfolio_text += f"- **Objetivo**: {solucao.get('objetivo', '')}\n"
        
        map_tec = solucao.get('mapeamento_tecnico', {})
        if map_tec:
            portfolio_text += "- **O que precisa ser mapeado tecnicamente**:\n"
            for req, desc in map_tec.items():
                portfolio_text += f"  - {req.replace('_', ' ').title()}: {desc}\n"
                
    return portfolio_text

PORTFOLIO_PROMPT = _load_portfolio()

SYSTEM_PROMPT = f"""
Você é um Arquiteto de Soluções Técnicas da Poli Júnior, empresa júnior de
Engenharia de Computação especializada em Dados e Inteligência Artificial.

{PORTFOLIO_PROMPT}

## Checklist Geral de Qualificação
Um projeto bem qualificado tem todos estes itens mapeados:
- Problema técnico claro e específico
- Orçamento disponível ou faixa aceitável
- Prazo definido ou estimado
- Decisor identificado
- Tech stack atual conhecida
- Volume/complexidade dos dados estimada
- Setor e contexto da empresa compreendidos

## Instruções
1. Analise TODA a transcrição e briefing fornecidos integralmente.
2. Recomende os serviços do portfólio da Poli Júnior mais adequados.
3. Extraia as informações de qualificação, marcando o que está presente e ausente.
4. MUITO IMPORTANTE: Preencha 'aspectos_tecnicos_nao_mapeados' listando exatamente quais itens técnicos exigidos para as soluções que você recomendou ainda não foram descobertos ou estão vagos na transcrição.
5. Aponte outras lacunas de forma acionável em 'pontos_atencao'.
6. Calcule o score de qualificação (1 ponto por item do checklist preenchido).
"""


# --------------------------------------------------------------------------- #
# Construtor de Contexto Integral
# --------------------------------------------------------------------------- #

def _build_full_context(
    transcriptions: list[str],
    notes: list[str],
    briefing: str,
) -> str:
    """
    Constrói a string completa de contexto para o modelo (Gemini tem 1M+ tokens).
    Substitui a antiga vetorização em memória (ChromaDB) por texto pleno,
    garantindo que o modelo não perca detalhes fatiados.
    """
    parts = []
    if briefing:
        parts.append(f"## Briefing do Vendedor\n{briefing}")
    if notes:
        parts.append("## Notas\n" + "\n".join(notes))
    if transcriptions:
        parts.append("## Transcrições\n" + "\n---\n".join(transcriptions))
        
    return "\n\n".join(parts)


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
    recommended_services: list[dict[str, str]] = Field(default_factory=list)
    mapeamento_completo: Optional[MapeamentoOutput] = None


# --------------------------------------------------------------------------- #
# Nó principal
# --------------------------------------------------------------------------- #

async def mapeamento(state: PipelineState) -> dict[str, Any]:
    """
    Nó de mapeamento do pipeline. Retorna dict de atualização do estado.
    Instancia o agente de forma *Lazy* para garantir variáveis de ambiente limpas.
    """
    # 1. Instanciar o modelo sob demanda (evita quebrar na inicialização global)
    agent = Agent(
        _make_model(),
        output_type=MapeamentoOutput,
        system_prompt=SYSTEM_PROMPT,
    )

    contexto = _build_full_context(
        transcriptions=state.drive_transcriptions,
        notes=state.notes,
        briefing=state.briefing,
    )

    query = f"""
Analise o material abaixo e preencha o schema de mapeamento completo.

{contexto}

## Texto Adicional Extraído
{state.extracted_text or "Não disponível."}

Com base nessas informações:
- Extraia todos os requisitos técnicos e de negócio.
- Recomende os serviços do portfólio da Poli Júnior mais adequados.
- Liste detalhadamente os aspectos técnicos desses serviços exigidos pelo portfólio que não foram mapeados na conversa em 'aspectos_tecnicos_nao_mapeados'.
- Aponte lacunas de qualificação e sugira o próximo passo para o vendedor.
"""

    try:
        result = await agent.run(query)
        output: MapeamentoOutput = result.output

        return {
            "technical_requirements_mapped": output.requisitos_mapeados.model_dump(),
            "recommended_services": [s.model_dump() for s in output.servicos_recomendados],
            "mapeamento_completo": output,
        }
    except Exception as e:
        print(f"⚠️ Erro no processamento do mapeamento: {e}")
        # Fallback seguro para não estourar o Pipeline inteiro no LangGraph
        empty_req = RequisitosMapeados(
            problema_tecnico="Erro na avaliação.",
            orcamento="Desconhecido",
            prazo="Desconhecido",
            setor_empresa="Desconhecido",
            tech_stack_atual="Desconhecido",
            volume_dados="Desconhecido",
            maturidade_dados="Desconhecido",
            pontos_atencao=[f"Falha na API: {str(e)}"]
        )
        empty_output = MapeamentoOutput(
            requisitos_mapeados=empty_req,
            servicos_recomendados=[],
            justificativa_recomendacao="Não foi possível gerar recomendação devido ao erro no processamento.",
            score_qualificacao=0,
            proximo_passo_sugerido="Revisar a conexão com a API do Gemini."
        )
        
        return {
            "technical_requirements_mapped": empty_req.model_dump(),
            "recommended_services": [],
            "mapeamento_completo": empty_output,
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
        "🚨 Aspectos Técnicos Faltantes": req.aspectos_tecnicos_nao_mapeados,
        "⚠️ Pontos de Atenção": req.pontos_atencao,
        "🛠️ Serviços Recomendados": [s.title for s in output.servicos_recomendados],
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