"""
Pipeline simples de processamento de propostas.

Markdown
 ↓
Gemini → metadata + seções
 ↓
criação de chunks
"""

import os
import json
import re
from pathlib import Path

from google import genai

INPUT_DIR = Path("markdown")

OUTPUT_META = Path("output/metadata")
OUTPUT_CHUNKS = Path("output/chunks")

OUTPUT_META.mkdir(parents=True, exist_ok=True)
OUTPUT_CHUNKS.mkdir(parents=True, exist_ok=True)

MODEL = "gemini-2.5-flash"
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def load_markdown(md_path):

    print(f"\n📄 Lendo {md_path.name}")

    markdown = md_path.read_text(encoding="utf-8")

    return markdown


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

def process_markdown(md_path):

    markdown = load_markdown(md_path)

    # análise Gemini
    data = analyze_proposal(markdown)

    # salvar metadata
    meta_file = OUTPUT_META / f"{md_path.stem}.json"

    meta_file.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("✓ metadata salva")

    # criar chunks
    chunks = build_chunks(data)

    chunk_file = OUTPUT_CHUNKS / f"{md_path.stem}_chunks.json"

    chunk_file.write_text(
        json.dumps(chunks, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("✓ chunks criados")

def run_pipeline():

    files = list(INPUT_DIR.glob("*.md"))

    print(f"\n📚 {len(files)} arquivos markdown encontrados")

    for md in files:

        try:

            process_markdown(md)

        except Exception as e:

            print("❌ erro:", e)


if __name__ == "__main__":

    run_pipeline()