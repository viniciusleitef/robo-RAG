from pathlib import Path
import fitz  # pymupdf


def load_pdf_text(pdf_path: Path) -> str:
    """
    Extrai todo o texto de um PDF e retorna como string.
    """
    doc = fitz.open(pdf_path)
    pages_text = []

    for page in doc:
        text = page.get_text()
        if text:
            pages_text.append(text)

    doc.close()
    return "\n".join(pages_text)


def load_all_pdfs(pdfs_dir) -> dict:
    """
    Lê todos os PDFs de um diretório e retorna:
    {
        "nome_do_arquivo.pdf": "texto extraído..."
    }
    """
    pdfs_dir = Path(pdfs_dir) 

    pdf_texts = {}

    for pdf_file in pdfs_dir.glob("*.pdf"):
        print(f"📄 Lendo {pdf_file.name}")
        pdf_texts[pdf_file.name] = load_pdf_text(pdf_file)

    return pdf_texts
