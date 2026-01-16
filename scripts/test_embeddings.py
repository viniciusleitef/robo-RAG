from pathlib import Path
from dotenv import load_dotenv

from rag.pdf_loader import load_all_pdfs
from rag.text_splitter import split_text_into_chunks
from rag.embeddings import embed_texts, embed_query

load_dotenv()

pdfs_path = Path("data/livros")
pdf_texts = load_all_pdfs(pdfs_path)

# pega só um PDF para teste
text = list(pdf_texts.values())[0]
chunks = split_text_into_chunks(text)

print(f"Gerando embeddings para {len(chunks[:5])} chunks...")
vectors = embed_texts(chunks[:5])

print(f"Dimensão do vetor: {len(vectors[0])}")

query_vector = embed_query("O que é tecnologia do cuidado?")
print(f"Dimensão do vetor da pergunta: {len(query_vector)}")
