<<<<<<< HEAD
"""
get_similar_propostas.py

O que este arquivo faz:
  1. Pega textos (propostas antigas, transcrições) em metadados (JSON) e transforma em vetores
  2. Guarda esses vetores no Qdrant Cloud
  3. A ideia é que quando chegar uma reunião nova, busca quais propostas antigas são mais parecidas

Instalar:
  pip install qdrant-client sentence-transformers
"""

import json
import os
import uuid
from pathlib import Path
from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from sentence_transformers import SentenceTransformer


# =========================================================================== #
# PASSO 1 — Configurações globais
# =========================================================================== #

QDRANT_URL    = "https://bf2cb3cf-884f-43a0-8511-f9dcfd99d010.europe-west3-0.gcp.cloud.qdrant.io:6333"
QDRANT_APIKEY = os.environ.get("QDRANT_API_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.9n0zlAQ8my0kkydPsUr6YybBlUdnN4lofWHyFRmMRs8")

# Nome das coleções (como "tabelas" no Qdrant)
COLECAO_PROPOSTAS = "propostas_poli_junior"
COLECAO_REUNIAO   = "reuniao_atual"

# Modelo de embedding — roda local, sem API key
MODELO_EMBEDDING = "all-MiniLM-L6-v2"
TAMANHO_VETOR    = 384


# =========================================================================== #
# PASSO 2 — Cliente e modelo (carregados uma única vez)
# =========================================================================== #

_cliente: QdrantClient | None = None
_modelo: SentenceTransformer | None = None


def get_cliente() -> QdrantClient:
    """Retorna o cliente Qdrant Cloud (cria na primeira vez)."""
    global _cliente
    if _cliente is None:
        _cliente = QdrantClient(url=QDRANT_URL, api_key=QDRANT_APIKEY)
    return _cliente


def get_modelo() -> SentenceTransformer:
    """Retorna o modelo de embedding (baixa na primeira vez ~80MB)."""
    global _modelo
    if _modelo is None:
        print("⏳ Baixando modelo de embedding (só na primeira vez)...")
        _modelo = SentenceTransformer(MODELO_EMBEDDING)
        print("✅ Modelo pronto!")
    return _modelo


# =========================================================================== #
# PASSO 3 — Transformar texto em vetores (embedding)
# =========================================================================== #

def texto_para_vetor(textos: list[str]) -> list[list[float]]:
    """
    Recebe uma lista de textos e devolve uma lista de vetores.

    Exemplo:
        textos  = ["pipeline de dados", "chatbot com IA"]
        vetores = [[0.12, 0.87, ...], [0.91, 0.02, ...]]
    """
    vetores = get_modelo().encode(textos, show_progress_bar=False)
    return vetores.tolist()


# =========================================================================== #
# PASSO 4 — Quebrar texto longo em pedaços menores (chunks)
# =========================================================================== #

def quebrar_em_chunks(texto: str, tamanho: int = 200, overlap: int = 30) -> list[str]:
    """
    Divide um texto longo em pedaços menores com sobreposição.

    Por que overlap? Para não perder contexto na fronteira entre chunks.
    Ex com tamanho=5, overlap=2:
        texto   = "A B C D E F G H"
        chunk 1 = "A B C D E"
        chunk 2 =       "D E F G H"  ← repete D e E
    """
    palavras = texto.split()
    chunks, i = [], 0
    while i < len(palavras):
        chunks.append(" ".join(palavras[i : i + tamanho]))
        i += tamanho - overlap
    return chunks


# =========================================================================== #
# PASSO 5 — Garantir que a coleção existe no Qdrant
# =========================================================================== #

def _garantir_colecao(nome: str) -> None:
    cliente = get_cliente()
    existentes = [c.name for c in cliente.get_collections().collections]
    if nome not in existentes:
        cliente.create_collection(
            collection_name=nome,
            vectors_config=VectorParams(
                size=TAMANHO_VETOR,
                distance=Distance.COSINE,
            ),
        )
        print(f"✅ Coleção '{nome}' criada.")


# =========================================================================== #
# PASSO 6 — Indexar propostas antigas
# =========================================================================== #

def indexar_proposta(texto: str, metadata: dict[str, Any]) -> int:
    """
    Vetoriza uma proposta e salva no Qdrant.
    Fluxo: texto → chunks → vetores → Qdrant

    Args:
        texto:    conteúdo completo da proposta (markdown ou texto)
        metadata: informações sobre a proposta (cliente, setor, serviços...)

    Retorna o número de chunks inseridos.
    """
    _garantir_colecao(COLECAO_PROPOSTAS)

    chunks = quebrar_em_chunks(texto)
    if not chunks:
        return 0

    vetores = texto_para_vetor(chunks)

    pontos = [
        PointStruct(
            id=str(uuid.uuid4()),
            vector=vetor,
            payload={
                **metadata,
                "chunk_texto": chunk,
                "chunk_index": i,
            },
        )
        for i, (chunk, vetor) in enumerate(zip(chunks, vetores))
    ]

    get_cliente().upsert(collection_name=COLECAO_PROPOSTAS, points=pontos)
    print(f"  ↳ {len(pontos)} chunks indexados — cliente: {metadata.get('cliente', '?')}")
    return len(pontos)


def indexar_pasta_propostas(
    pasta_md: str = "markdown",
    pasta_metadata: str = "output/metadata",
) -> None:
    """
    Lê todos os .md de uma pasta e indexa no Qdrant.
    Usa os metadados gerados pelo process_markdown.py se existirem.

    Rode isso UMA VEZ para fazer o setup inicial:
        python qdrant_store.py
    """
    dir_md   = Path(pasta_md)
    dir_meta = Path(pasta_metadata)
    arquivos = list(dir_md.glob("*.md"))

    print(f"\n📚 Indexando {len(arquivos)} propostas...")

    for md_path in arquivos:
        print(f"\n📄 {md_path.name}")
        texto    = md_path.read_text(encoding="utf-8")
        metadata = {"cliente": md_path.stem, "fonte": md_path.name}

        meta_path = dir_meta / f"{md_path.stem}.json"
        if meta_path.exists():
            metadata.update(json.loads(meta_path.read_text(encoding="utf-8")))

        indexar_proposta(texto, metadata)

    print("\n✅ Todas as propostas indexadas!")


# =========================================================================== #
# PASSO 7 — Indexar reunião atual
# =========================================================================== #

def indexar_reuniao_atual(
    transcricoes: list[str],
    notes: list[str],
    briefing: str,
) -> None:
    """
    Vetoriza o conteúdo da reunião atual no Qdrant.
    Recria a coleção do zero a cada reunião nova.
    """
    cliente = get_cliente()

    existentes = [c.name for c in cliente.get_collections().collections]
    if COLECAO_REUNIAO in existentes:
        cliente.delete_collection(COLECAO_REUNIAO)

    _garantir_colecao(COLECAO_REUNIAO)

    texto_completo = (
        f"BRIEFING DO VENDEDOR:\n{briefing}\n\n"
        f"NOTAS DA REUNIÃO:\n" + "\n".join(notes) + "\n\n"
        f"TRANSCRIÇÃO:\n" + "\n".join(transcricoes)
    )

    chunks  = quebrar_em_chunks(texto_completo, tamanho=150, overlap=20)
    vetores = texto_para_vetor(chunks)

    pontos = [
        PointStruct(
            id=str(uuid.uuid4()),
            vector=vetor,
            payload={"chunk_texto": chunk, "chunk_index": i},
        )
        for i, (chunk, vetor) in enumerate(zip(chunks, vetores))
    ]

    cliente.upsert(collection_name=COLECAO_REUNIAO, points=pontos)
    print(f"✅ Reunião indexada: {len(pontos)} chunks.")


# =========================================================================== #
# PASSO 8 — Buscar na reunião atual
# =========================================================================== #

def buscar_na_reuniao(pergunta: str, top_k: int = 5) -> str:
    """
    Busca os trechos mais relevantes da reunião atual para uma pergunta.
    Retorna os trechos concatenados como string para passar ao LLM.
    """
    vetor   = texto_para_vetor([pergunta])[0]
    results = get_cliente().query_points(
        collection_name=COLECAO_REUNIAO,
        query=vetor,
        limit=top_k,
    ).points

    trechos = [r.payload["chunk_texto"] for r in results]
    return "\n\n---\n\n".join(trechos)


# =========================================================================== #
# PASSO 9 — Buscar propostas similares
# =========================================================================== #

def buscar_propostas_similares(texto_reuniao: str, top_k: int = 3) -> list[dict[str, Any]]:
    """
    Dado um texto da reunião atual, encontra as propostas antigas mais similares.

    Retorna lista de dicts com:
        - cliente, setor, tipo_projeto, serviços
        - trecho mais relevante da proposta
        - score de similaridade (0 a 1, quanto maior mais similar)
    """
    vetor   = texto_para_vetor([texto_reuniao])[0]
    results = get_cliente().query_points(
        collection_name=COLECAO_PROPOSTAS,
        query=vetor,
        limit=top_k * 3,  # busca mais para deduplicar por cliente
        with_payload=True,
    ).points

    propostas, ja_vistos = [], set()

    for r in results:
        cliente = r.payload.get("cliente", "Desconhecido")
        if cliente in ja_vistos:
            continue
        ja_vistos.add(cliente)

        propostas.append({
            "cliente":            cliente,
            "setor":              r.payload.get("setor", ""),
            "tipo_projeto":       r.payload.get("tipo_projeto", ""),
            "servicos":           r.payload.get("servicos", []),
            "resumo":             r.payload.get("resumo", ""),
            "trecho_relevante":   r.payload.get("chunk_texto", ""),
            "score_similaridade": round(r.score, 3),
        })

        if len(propostas) == top_k:
            break

    return propostas


# =========================================================================== #
# Execução direta — setup inicial
# =========================================================================== #

if __name__ == "__main__":
    indexar_pasta_propostas(
        pasta_md="markdown",
        pasta_metadata="output/metadata",
    )

    print("\n🔍 Teste de busca:")
    similares = buscar_propostas_similares("pipeline de dados para empresa de varejo")
    for p in similares:
        print(f"  • {p['cliente']} (score: {p['score_similaridade']})")
=======
import os
from pathlib import Path
from docling.document_converter import DocumentConverter

PDF_FOLDER = "Propostas"
OUTPUT_FOLDER = "markdown"

# cria pasta de saída se não existir
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


class PDFMarkdownConverter:

    def __init__(self):
        print("Inicializando DocumentConverter...")
        self.converter = DocumentConverter()

    def convert_pdf(self, pdf_path):
        """Converte um PDF para markdown"""

        print(f"Convertendo: {pdf_path.name}")

        result = self.converter.convert(str(pdf_path))

        markdown = result.document.export_to_markdown()

        output_file = Path(OUTPUT_FOLDER) / f"{pdf_path.stem}.md"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown)

        print(f"✔ Salvo: {output_file.name}")


def run_pipeline():

    pdf_folder = Path(PDF_FOLDER)

    pdf_files = list(pdf_folder.glob("*.pdf"))

    print(f"\nEncontrados {len(pdf_files)} PDFs\n")

    converter = PDFMarkdownConverter()

    for pdf in pdf_files:
        try:
            converter.convert_pdf(pdf)
        except Exception as e:
            print(f"Erro em {pdf.name}: {e}")


if __name__ == "__main__":
    run_pipeline()
>>>>>>> a9f1afe (Interface final feita, conectada ao get_contet e enrich_notes.)
