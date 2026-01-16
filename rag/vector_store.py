import os
import faiss
import pickle
import numpy as np


def create_faiss_index(embeddings: np.ndarray):
    """
    Cria um índice FAISS global a partir dos embeddings
    """
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype("float32"))
    return index


def save_vector_store(index, chunks, save_path: str):
    """
    Salva:
    - índice FAISS
    - chunks (texto + metadata)
    """
    os.makedirs(save_path, exist_ok=True)

    faiss.write_index(index, os.path.join(save_path, "index.faiss"))

    with open(os.path.join(save_path, "chunks.pkl"), "wb") as f:
        pickle.dump(chunks, f)


def load_vector_store(load_path: str):
    """
    Carrega:
    - índice FAISS
    - chunks (texto + metadata)
    """
    index = faiss.read_index(os.path.join(load_path, "index.faiss"))

    with open(os.path.join(load_path, "chunks.pkl"), "rb") as f:
        chunks = pickle.load(f)

    return index, chunks
