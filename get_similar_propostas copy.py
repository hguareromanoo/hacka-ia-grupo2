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
