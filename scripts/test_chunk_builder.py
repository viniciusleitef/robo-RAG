from rag.pdf_loader import load_all_pdfs
from rag.chunk_builder import build_chunks_from_books

books = load_all_pdfs("data/livros")
chunks = build_chunks_from_books(books)

print("Total de chunks:", len(chunks))
print("Exemplo:")
print(chunks[0]["metadata"])
print(chunks[0]["text"][:200])
