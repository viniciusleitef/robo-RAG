import numpy as np
from rag.embeddings import embed_query

def search_in_book(index, texts, query, top_k=5):
    """
    Busca os chunks mais relevantes para uma pergunta
    """
    query_embedding = embed_query(query)
    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        results.append(texts[idx])

    return results
