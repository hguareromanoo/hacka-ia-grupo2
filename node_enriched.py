"""
Pipeline de Enriquecimento de Ata — Poli Júnior NDados Hackathon 2026.1

Fluxo:
    transcrição + notas + company_context
            ↓
      node_enriched.py  (este arquivo)
            ↓
      ata enriquecida pronta (JSON + Markdown)

      
Especificado do enrich_notes

Spec: enrich_node.md

Inputs (do State):
    notes               (list[dict])  — notas originais do CRM
    extracted_text      (str)         — transcrição do arquivo enviado via Streamlit
    drive_transcriptions(list[str])   — transcrições extraídas de links do Drive
    company_context     (str)         — pesquisa de mercado do nó get_context
    briefing            (str)         — nuances/contexto do vendedor

Output (no State):
    enriched_ata        (str)         — Markdown da ata enriquecida
    enriched_ata_json   (dict)        — mesmo conteúdo em JSON estruturado
    enrich_notes_error  (str | None)  — mensagem de erro, se houver
"""


import json
import os
import re
from typing import Any, Dict, List, Optional, Union

from dotenv import load_dotenv
from google import genai


# =========================================================
# 0. CONFIG
# =========================================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY não encontrada no arquivo .env")

DEFAULT_GEMINI_MODEL = "gemini-2.5-pro"

# =========================================================
# 1. NORMALIZAÇÃO DE INPUTS
# =========================================================

def normalize_whitespace(text: str) -> str:
    """Remove espaços e quebras de linha excessivos."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def normalize_transcript(raw: Union[str, dict, list, None]) -> str:
    """
    Converte transcrição em múltiplos formatos para texto plano.

    Suporta:
    - str pura
    - dict Whisper (chaves: text, transcript, content, segments, utterances…)
    - list de strings ou dicts com speaker/text
    """
    if not raw:
        return ""

    if isinstance(raw, str):
        return normalize_whitespace(raw)

    if isinstance(raw, dict):
        for key in ("text", "transcript", "content"):
            if key in raw and isinstance(raw[key], str):
                return normalize_whitespace(raw[key])
        for key in ("segments", "utterances", "messages", "chunks"):
            if key in raw and isinstance(raw[key], list):
                return normalize_transcript(raw[key])
        return normalize_whitespace(json.dumps(raw, ensure_ascii=False, indent=2))

    if isinstance(raw, list):
        lines = []
        for item in raw:
            if isinstance(item, str):
                lines.append(item)
            elif isinstance(item, dict):
                speaker = (
                    item.get("speaker")
                    or item.get("role")
                    or item.get("name")
                    or item.get("participant")
                    or ""
                )
                text = (
                    item.get("text")
                    or item.get("content")
                    or item.get("utterance")
                    or item.get("message")
                    or ""
                )
                if text:
                    lines.append(f"{speaker}: {text}" if speaker else text)
            else:
                lines.append(str(item))
        return normalize_whitespace("\n".join(lines))

    return normalize_whitespace(str(raw))


def compile_transcriptions(
    extracted_text: str,
    drive_transcriptions: List[str],
) -> str:
    """
    Junta a transcrição do arquivo Streamlit com as transcrições do Drive
    em um único bloco de texto, separando-as por marcador quando há mais de uma.
    """
    parts: List[str] = []

    t = normalize_transcript(extracted_text)
    if t:
        parts.append(t)

    for i, dt in enumerate(drive_transcriptions or [], start=1):
        t = normalize_transcript(dt)
        if t:
            label = f"[Transcrição Drive {i}]" if len(drive_transcriptions) > 1 else "[Transcrição Drive]"
            parts.append(f"{label}\n{t}")

    return "\n\n".join(parts)


def compile_notes(notes: List[dict]) -> str:
    """
    Serializa as notas do CRM para texto plano.
    Cada nota vira um bloco numerado com todos os campos disponíveis.
    """
    if not notes:
        return ""
    lines: List[str] = []
    for i, note in enumerate(notes, start=1):
        lines.append(f"[Nota CRM {i}]")
        if isinstance(note, dict):
            for k, v in note.items():
                lines.append(f"  {k}: {v}")
        else:
            lines.append(f"  {note}")
    return "\n".join(lines)


# =========================================================
# 2. PARSE DO COMPANY_CONTEXT (markdown do get_context)
# =========================================================

def parse_company_context(company_context_md: str) -> Dict[str, Any]:
    """
    Extrai os blocos estruturados do markdown gerado pelo get_context:
    Key Insights, Industry Trends e Potential Angles.
    """
    text = normalize_whitespace(company_context_md or "")

    def extract(pattern: str) -> str:
        match = re.search(pattern, text, flags=re.DOTALL | re.IGNORECASE)
        return match.group(1).strip() if match else ""

    company = extract(r"##\s*🏢\s*Contexto de Venda:\s*(.+?)(?:\n|$)")
    key_insights = extract(r"###\s*💡\s*Key Insights.*?\n(.*?)(?=\n###|\Z)")
    industry_trends = extract(r"###\s*📈\s*Industry Trends.*?\n(.*?)(?=\n###|\Z)")
    potential_angles_block = extract(r"###\s*🎯\s*Potential Angles for Poli Júnior\s*\n(.*)$")

    angles: Dict[str, str] = {
        "engenharia_dados_rpa": "",
        "ciencia_dados": "",
        "inteligencia_negocios": "",
        "inteligencia_artificial": "",
    }

    if potential_angles_block:
        angle_patterns = {
            "engenharia_dados_rpa":    r"-\s*\*\*Engenharia de Dados[^:]*:\*\*\s*(.*?)(?=\n-\s*\*\*|\Z)",
            "ciencia_dados":           r"-\s*\*\*Ciência de Dados[^:]*:\*\*\s*(.*?)(?=\n-\s*\*\*|\Z)",
            "inteligencia_negocios":   r"-\s*\*\*Inteligência de Negócios[^:]*:\*\*\s*(.*?)(?=\n-\s*\*\*|\Z)",
            "inteligencia_artificial": r"-\s*\*\*Inteligência Artificial[^:]*:\*\*\s*(.*?)(?=\n-\s*\*\*|\Z)",
        }
        for key, pattern in angle_patterns.items():
            m = re.search(pattern, potential_angles_block, flags=re.DOTALL | re.IGNORECASE)
            if m:
                angles[key] = normalize_whitespace(m.group(1))

    return {
        "company_name_from_context": company,
        "key_insights": key_insights,
        "industry_trends": industry_trends,
        "potential_angles": angles,
        "raw_markdown": text,
    }


# =========================================================
# 3. SCHEMA DO OUTPUT
# =========================================================

def empty_enriched_minutes() -> Dict[str, Any]:
    """Retorna a estrutura vazia da ata enriquecida (usado como schema no prompt)."""
    return {
        "identificacao": {
            "cliente": "",
            "data": "",
            "participantes": [],
            "contato_principal": "",
            "cargo": "",
            "origem": "ata_enriquecida",
        },
        "resumo_executivo": "",
        "contexto_cliente_mercado": {
            "fatos_reuniao": [],
            "contexto_externo": [],
        },
        "principais_pontos_discutidos": {
            "dores": [],
            "objetivos": [],
            "processos_atuais": [],
            "stack_citada": [],
            "restricoes": [],
            "sinais_de_urgencia": [],
        },
        "diagnostico_preliminar": {
            "confirmado": [],
            "hipoteses_a_validar": [],
        },
        "oportunidades_poli_junior": {
            "engenharia_dados_rpa": "",
            "ciencia_dados": "",
            "inteligencia_negocios": "",
            "inteligencia_artificial": "",
        },
        "lacunas_de_escopo": [],
        "proximos_passos": [],
        "observacoes": [],
    }


# =========================================================
# 4. CHECKLIST DE QUALIFICAÇÃO
# =========================================================

QUALIFICATION_CHECKLIST_ITEMS = [
    "Budget / orçamento do projeto foi discutido?",
    "Prazo ou urgência foi mencionado?",
    "O decisor final foi identificado (quem aprova a contratação)?",
    "A stack tecnológica atual foi mapeada?",
    "O volume de dados foi estimado?",
    "As integrações de sistemas necessárias foram discutidas?",
    "Existe alguma restrição contratual, de LGPD ou de NDA mencionada?",
    "O processo atual (as-is) foi descrito com clareza suficiente para dimensionar esforço?",
]


# =========================================================
# 5. MONTAGEM DO PROMPT  (spec: <CRM_NOTES> <TRANSCRIPTIONS> <RESEARCH_CONTEXT> <BRIEFING>)
# =========================================================

def build_enriched_minutes_prompt(
    notes_text: str,
    transcriptions_text: str,
    company_context: Dict[str, Any],
    briefing: str,
    metadata: Dict[str, Any],
) -> str:
    example_schema = json.dumps(empty_enriched_minutes(), ensure_ascii=False, indent=2)
    checklist_block = "\n".join(f"- {item}" for item in QUALIFICATION_CHECKLIST_ITEMS)

    return f"""
Você é um analista comercial técnico sênior da Poli Júnior — empresa júnior de engenharia da USP.

Sua tarefa é gerar uma ATA ENRIQUECIDA em JSON a partir de 4 insumos:
1. <CRM_NOTES>       — notas originais do CRM. Base factual de partida.
2. <TRANSCRIPTIONS>  — transcrições da reunião (arquivo Streamlit + Drive). Fonte principal da verdade.
3. <RESEARCH_CONTEXT>— pesquisa de mercado sobre a empresa/cargo. Enriquece a interpretação, mas NUNCA inventa fatos da reunião.
4. <BRIEFING>        — nuances e contexto adicional do vendedor. Complementa onde a transcrição é ambígua.

HIERARQUIA DE PRIORIDADE (em caso de conflito):
  transcrições > CRM notes > briefing > contexto externo

REGRAS FUNDAMENTAIS:
- Diferencie: fatos confirmados na reunião vs. contexto externo vs. hipóteses a validar.
- Retorne SOMENTE JSON válido. Sem markdown, sem comentários, sem trailing commas.
- Quando não souber algo, deixe campo vazio ou lista vazia. Não invente.

OBJETIVO:
Produzir material que permita à equipe de projetos da Poli Júnior:
- Entender o contexto e as dores do cliente sem rever a gravação
- Identificar o que ainda falta perguntar para dimensionar a proposta
- Conectar o caso aos 4 pilares do portfólio (Engenharia de Dados, Ciência de Dados, BI, IA)

CHECKLIST DE QUALIFICAÇÃO — LACUNAS DE ESCOPO:
Para cada item abaixo, avalie se foi abordado. Se NÃO foi, inclua em "lacunas_de_escopo".
Use raciocínio contextual — não basta a palavra aparecer, o tema precisa ter sido discutido.

{checklist_block}

ESQUEMA DE SAÍDA ESPERADO:
{example_schema}

INSTRUÇÕES DE PREENCHIMENTO:
- "identificacao": preencha quando inferível com segurança pelas notas e transcrição.
- "resumo_executivo": 3 a 5 frases diretas em linguagem de negócio.
- "contexto_cliente_mercado.fatos_reuniao": apenas o que tem apoio nas notas ou transcrição.
- "contexto_cliente_mercado.contexto_externo": apenas o que vem do research externo.
- "principais_pontos_discutidos.dores": dores explicitamente mencionadas pelo cliente.
- "principais_pontos_discutidos.stack_citada": todas as ferramentas e sistemas citados.
- "principais_pontos_discutidos.sinais_de_urgencia": SLAs, prazos, pressão de liderança.
- "diagnostico_preliminar.confirmado": fatos que impactam escopo e proposta diretamente.
- "diagnostico_preliminar.hipoteses_a_validar": o que parece provável mas não foi confirmado.
- "oportunidades_poli_junior": sintetize o encaixe em cada pilar. Vazio se não se aplicar.
- "lacunas_de_escopo": resultado da checklist + outras lacunas que você identificar.
- "proximos_passos": ações concretas com responsável implícito.

METADADOS:
{json.dumps(metadata, ensure_ascii=False, indent=2)}

<CRM_NOTES>
{notes_text or "(nenhuma nota CRM fornecida)"}
</CRM_NOTES>

<TRANSCRIPTIONS>
{transcriptions_text or "(nenhuma transcrição fornecida)"}
</TRANSCRIPTIONS>

<RESEARCH_CONTEXT>
{json.dumps(company_context, ensure_ascii=False, indent=2)}
</RESEARCH_CONTEXT>

<BRIEFING>
{briefing or "(nenhum briefing fornecido)"}
</BRIEFING>
""".strip()


# =========================================================
# 6. LIMPEZA DO JSON RETORNADO PELO GEMINI
# =========================================================

def clean_json_text(text: str) -> str:
    """Remove cercas markdown e extrai o bloco JSON principal."""
    text = text.strip()

    if text.startswith("```json"):
        text = text[len("```json"):].strip()
    elif text.startswith("```"):
        text = text[3:].strip()

    if text.endswith("```"):
        text = text[:-3].strip()

    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        text = text[start:end + 1]

    return text.strip()


# =========================================================
# 7. CHAMADA AO GEMINI
# =========================================================

def generate_enriched_minutes_with_gemini(
    notes_text: str,
    transcriptions_text: str,
    company_context: Dict[str, Any],
    briefing: str,
    metadata: Dict[str, Any],
    model: str = DEFAULT_GEMINI_MODEL,
) -> Dict[str, Any]:
    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = build_enriched_minutes_prompt(
        notes_text=notes_text,
        transcriptions_text=transcriptions_text,
        company_context=company_context,
        briefing=briefing,
        metadata=metadata,
    )

    print(f"\n[node_enriched] Chamando Gemini ({model})...")
    response = client.models.generate_content(model=model, contents=prompt)

    text = clean_json_text(response.text or "")

    try:
        data = json.loads(text)
        print("[node_enriched] ✅ JSON parseado com sucesso.")
    except json.JSONDecodeError as e:
        print(f"[node_enriched] ❌ Falha ao parsear JSON: {e}")
        data = empty_enriched_minutes()
        data["observacoes"].append("Falha ao parsear JSON retornado pelo Gemini.")
        data["observacoes"].append(text[:500])

    return data


# =========================================================
# 8. NÓ PRINCIPAL  (contrato do spec)
# =========================================================

def enrich_notes(state: dict) -> dict:
    """
    Nó do pipeline. Consome os inputs do spec e retorna a ata enriquecida.

    State esperado (spec enrich_node.md):
        notes                (list[dict]) — notas originais do CRM
        extracted_text       (str)        — transcrição do arquivo enviado via Streamlit
        drive_transcriptions (list[str])  — transcrições extraídas de links do Drive
        company_context      (str)        — markdown do nó get_context
        briefing             (str)        — nuances do vendedor
        metadata             (dict)       — campos auxiliares: cliente, data, participantes…

    State retornado:
        enriched_ata         (str)        — Markdown da ata enriquecida  ← nome do spec
        enriched_ata_json    (dict)       — mesmo conteúdo em JSON estruturado
        enrich_notes_error   (str | None) — mensagem de erro, se houver
    """
    # --- leitura dos inputs do spec ---
    notes: List[dict]    = state.get("notes") or []
    extracted_text: str  = state.get("extracted_text") or ""
    drive_transcriptions = state.get("drive_transcriptions") or []
    company_context_md   = state.get("company_context") or ""
    briefing: str        = state.get("briefing") or ""
    metadata: dict       = state.get("metadata") or {}

    org_name = metadata.get("cliente") or state.get("org_name", "cliente")
    print(f"\n[enrich_notes] Enriquecendo ata para: {org_name}")

    # --- compilação dos insumos ---
    notes_text          = compile_notes(notes)
    transcriptions_text = compile_transcriptions(extracted_text, drive_transcriptions)
    company_context     = parse_company_context(company_context_md)

    try:
        data = generate_enriched_minutes_with_gemini(
            notes_text=notes_text,
            transcriptions_text=transcriptions_text,
            company_context=company_context,
            briefing=briefing,
            metadata=metadata,
            model=DEFAULT_GEMINI_MODEL,
        )
        md = render_enriched_minutes_markdown(data)
        return {
            "enriched_ata": md,           # ← nome do spec
            "enriched_ata_json": data,    # ← JSON estruturado (extra, não quebra o spec)
            "enrich_notes_error": None,
        }
    except Exception as e:
        error_msg = f"Erro ao enriquecer ata: {str(e)}"
        print(f"[enrich_notes] ❌ {error_msg}")
        return {
            "enriched_ata": "",
            "enriched_ata_json": empty_enriched_minutes(),
            "enrich_notes_error": error_msg,
        }


# =========================================================
# 9. RENDERIZAÇÃO EM MARKDOWN
# =========================================================

def render_enriched_minutes_markdown(data: Dict[str, Any]) -> str:
    """Converte o JSON da ata enriquecida em Markdown legível para o Streamlit."""
    ident  = data.get("identificacao", {})
    ctx    = data.get("contexto_cliente_mercado", {})
    pontos = data.get("principais_pontos_discutidos", {})
    diag   = data.get("diagnostico_preliminar", {})
    opps   = data.get("oportunidades_poli_junior", {})

    def bullets(items: List[str]) -> str:
        if not items:
            return "- *Não identificado.*"
        return "\n".join(f"- {x}" for x in items)

    participantes     = ident.get("participantes", [])
    participantes_str = ", ".join(participantes) if participantes else "*Não identificados*"

    md: List[str] = []

    md.append(f"# 📋 Ata Enriquecida — {ident.get('cliente', 'Cliente não identificado')}")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Identificação da Reunião")
    md.append("| Campo | Valor |")
    md.append("|---|---|")
    md.append(f"| **Cliente** | {ident.get('cliente', '')} |")
    md.append(f"| **Data** | {ident.get('data', '')} |")
    md.append(f"| **Contato principal** | {ident.get('contato_principal', '')} |")
    md.append(f"| **Cargo** | {ident.get('cargo', '')} |")
    md.append(f"| **Participantes** | {participantes_str} |")
    md.append("")

    md.append("## 2. Resumo Executivo")
    md.append(data.get("resumo_executivo", "*Não gerado.*"))
    md.append("")

    md.append("## 3. Contexto do Cliente e Mercado")
    md.append("### ✅ Fatos da Reunião")
    md.append(bullets(ctx.get("fatos_reuniao", [])))
    md.append("")
    md.append("### 🌐 Contexto Externo (Research)")
    md.append(bullets(ctx.get("contexto_externo", [])))
    md.append("")

    md.append("## 4. Principais Pontos Discutidos")
    sections_map = [
        ("dores",             "🔴 Dores"),
        ("objetivos",         "🎯 Objetivos"),
        ("processos_atuais",  "⚙️ Processos Atuais"),
        ("stack_citada",      "🛠️ Stack Tecnológica Citada"),
        ("restricoes",        "⚠️ Restrições"),
        ("sinais_de_urgencia","🚨 Sinais de Urgência"),
    ]
    for key, title in sections_map:
        md.append(f"### {title}")
        md.append(bullets(pontos.get(key, [])))
        md.append("")

    md.append("## 5. Diagnóstico Preliminar")
    md.append("### ✅ Confirmado")
    md.append(bullets(diag.get("confirmado", [])))
    md.append("")
    md.append("### 🤔 Hipóteses a Validar")
    md.append(bullets(diag.get("hipoteses_a_validar", [])))
    md.append("")

    md.append("## 6. Oportunidades para a Poli Júnior")
    pilares = [
        ("engenharia_dados_rpa",    "🔧 Engenharia de Dados / RPA"),
        ("ciencia_dados",           "📊 Ciência de Dados"),
        ("inteligencia_negocios",   "📈 Inteligência de Negócios (BI)"),
        ("inteligencia_artificial", "🤖 Inteligência Artificial"),
    ]
    for key, title in pilares:
        valor = opps.get(key, "")
        md.append(f"### {title}")
        md.append(valor if valor else "*Não identificado.*")
        md.append("")

    md.append("## 7. ⚠️ Lacunas de Escopo")
    md.append(bullets(data.get("lacunas_de_escopo", [])))
    md.append("")

    md.append("## 8. 📌 Próximos Passos")
    md.append(bullets(data.get("proximos_passos", [])))
    md.append("")

    observacoes = data.get("observacoes", [])
    if observacoes:
        md.append("## 9. 🗒️ Observações")
        md.append(bullets(observacoes))
        md.append("")

    return "\n".join(md)
