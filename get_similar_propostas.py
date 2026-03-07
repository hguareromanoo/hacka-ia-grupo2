"""
Pipeline simples de processamento de propostas.

PDF
 ↓
Docling → Markdown
 ↓
Gemini → metadata + seções
 ↓
criação de chunks
"""

import os
import json
import re
from pathlib import Path

from docling.document_converter import DocumentConverter
from google import genai

from dotenv import load_dotenv
load_dotenv()

# ================================
# CONFIG
# ================================

INPUT_DIR = Path("Propostas")

OUTPUT_MD = Path("output/markdown")
OUTPUT_META = Path("output/metadata")
OUTPUT_CHUNKS = Path("output/chunks")

OUTPUT_MD.mkdir(parents=True, exist_ok=True)
OUTPUT_META.mkdir(parents=True, exist_ok=True)
OUTPUT_CHUNKS.mkdir(parents=True, exist_ok=True)

MODEL = "gemini-1.5-flash"


# ================================
# CLIENT GEMINI
# ================================

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# ================================
# DOCLING
# ================================

converter = DocumentConverter()


# ================================
# PDF → MARKDOWN
# ================================

def pdf_to_markdown(pdf_path):

    print(f"\n📄 Convertendo {pdf_path.name}")

    result = converter.convert(str(pdf_path))

    markdown = result.document.export_to_markdown()

    return markdown


# ================================
# GEMINI ANALYSIS
# ================================

def analyze_proposal(markdown):

    prompt = f"""
Analise a proposta abaixo.

Retorne JSON no formato:

{{
 "cliente": "",
 "setor": "",
 "tipo_projeto": "",
 "servicos": [],
 "tecnologias": [],
 "resumo": "",
 "secoes": {{
   "problema": "",
   "solucao": "",
   "escopo": "",
   "tecnologias": "",
   "cronograma": "",
   "orcamento": ""
 }}
}}

Texto:

{markdown[:9000]}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    text = response.text

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return json.loads(match.group())

    return {}


# ================================
# CHUNKS
# ================================

def build_chunks(data):

    chunks = []

    sections = data.get("secoes", {})

    for section, text in sections.items():

        if text:

            chunks.append({
                "section": section,
                "text": text
            })

    return chunks


# ================================
# PROCESSAR PDF
# ================================

def process_pdf(pdf_path):

    markdown = pdf_to_markdown(pdf_path)

    # salvar markdown
    md_file = OUTPUT_MD / f"{pdf_path.stem}.md"
    md_file.write_text(markdown, encoding="utf-8")

    print("✓ markdown gerado")

    # análise Gemini
    data = analyze_proposal(markdown)

    # salvar metadata
    meta_file = OUTPUT_META / f"{pdf_path.stem}.json"
    meta_file.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("✓ metadata salva")

    # criar chunks
    chunks = build_chunks(data)

    chunk_file = OUTPUT_CHUNKS / f"{pdf_path.stem}_chunks.json"

    chunk_file.write_text(
        json.dumps(chunks, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("✓ chunks criados")


# ================================
# PIPELINE
# ================================

def run_pipeline():

    pdfs = list(INPUT_DIR.glob("*.pdf"))

    print(f"\n📚 {len(pdfs)} PDFs encontrados")

    for pdf in pdfs:

        try:

            process_pdf(pdf)

        except Exception as e:

            print("❌ erro:", e)


# ================================
# EXECUÇÃO
# ================================

if __name__ == "__main__":

    run_pipeline()