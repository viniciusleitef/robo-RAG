from rag.pdf_loader import load_all_pdfs
from rag.chunk_builder import build_chunks_from_books
from rag.embeddings import embed_query, embed_texts
from rag.vector_store import (
    create_faiss_index,
    save_vector_store,
    load_vector_store,
)

import os
import numpy as np

VECTOR_STORE_PATH = "vector_store"


def build_or_load_vector_store():
    """
    Cria o vector store se não existir.
    Caso exista, carrega do disco.
    """
    if os.path.exists(os.path.join(VECTOR_STORE_PATH, "index.faiss")):
        print("📦 Carregando vector store do disco...")
        index, chunks = load_vector_store(VECTOR_STORE_PATH)
        return index, chunks

    print("📚 Construindo vector store...")
    books = load_all_pdfs("data/livros")
    chunks = build_chunks_from_books(books)

    texts = [c["text"] for c in chunks]
    embeddings = embed_texts(texts)

    index = create_faiss_index(np.array(embeddings))
    save_vector_store(index, chunks, VECTOR_STORE_PATH)

    return index, chunks


def search_loop():
    index, chunks = build_or_load_vector_store()

    while True:
        question = input("\n❓ Pergunta (ou 'sair'): ")
        if question.lower() == "sair":
            break

        query_embedding = embed_query(question)

        # Converter para numpy array se for uma lista
        if isinstance(query_embedding, list):
            query_embedding = np.array(query_embedding)
        
        # Garantir que o array tenha a forma correta para FAISS (1, dimensão)
        if len(query_embedding.shape) == 1:
            query_embedding = query_embedding.reshape(1, -1)
        
        # Garantir que seja float32
        query_embedding = query_embedding.astype("float32")
        D, I = index.search(query_embedding.astype("float32"), k=5)

        print("\n🔎 Resultados encontrados:\n")

        for rank, (idx, score) in enumerate(zip(I[0], D[0]), start=1):
            chunk = chunks[idx]
            book = chunk["metadata"]["book"]

            print(f"--- Resultado {rank} ---")
            print(f"📘 Livro: {book}")
            print(f"📏 Score (distância): {score:.4f}")
            print(chunk["text"][:500])
            print()


if __name__ == "__main__":
    search_loop()
