import numpy as np

from rag.embeddings import embed_query
from rag.vector_store import load_vector_store
from rag.prompt import build_rag_prompt
from rag.llm import call_llm

VECTOR_STORE_PATH = "vector_store"

def answer_question(question: str, k: int = 5) -> str:
    # 1. Carrega index e chunks
    index, chunks = load_vector_store(VECTOR_STORE_PATH)

    # 2. Embedding da pergunta
    query_embedding = np.array([embed_query(question)]).astype("float32")

    # 3. Busca semântica
    _, indices = index.search(query_embedding, k)

    retrieved_chunks = [chunks[i] for i in indices[0]]

    # 4. Monta prompt
    prompt = build_rag_prompt(question, retrieved_chunks)

    # 5. Chama LLM
    answer = call_llm(prompt)

    return answer
