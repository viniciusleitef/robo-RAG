from pathlib import Path
from rag.pdf_loader import load_all_pdfs
from rag.text_splitter import split_text_into_chunks

pdfs_path = Path("data/livros")
pdf_texts = load_all_pdfs(pdfs_path)

for pdf_name, text in pdf_texts.items():
    chunks = split_text_into_chunks(text)

    print(f"\n📘 {pdf_name}")
    print(f"Total de chunks: {len(chunks)}")
    print("Exemplo de chunk:\n")
    print(chunks[0][:500])
