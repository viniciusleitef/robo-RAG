from rag.pdf_loader import load_all_pdfs
from rag.text_splitter import split_text_into_chunks
from rag.embeddings import embed_texts
from rag.vector_store import create_faiss_index, save_faiss_index

import os
import numpy as np

BASE_INDEX_PATH = "data/faiss_indexes"

pdfs = load_all_pdfs("data/livros")

for book_name, text in pdfs.items():
    print(f"\n📘 Processando {book_name}")

    chunks = split_text_into_chunks(text)
    embeddings = embed_texts(chunks)

    embeddings_np = np.array(embeddings).astype("float32")

    index = create_faiss_index(embeddings_np)

    save_path = os.path.join(BASE_INDEX_PATH, book_name.replace(".pdf", ""))
    save_faiss_index(index, chunks, save_path)

    print(f"✅ Índice salvo em: {save_path}")
