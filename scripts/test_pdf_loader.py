from pathlib import Path
from rag.pdf_loader import load_all_pdfs

pdfs_path = Path("data/livros")

texts = load_all_pdfs(pdfs_path)

for name, text in texts.items():
    print(f"\n===== {name} =====")
    print(text[:1000])  # mostra só o começo
