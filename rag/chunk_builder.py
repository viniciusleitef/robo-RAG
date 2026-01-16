from typing import List, Dict
from rag.text_splitter import split_text_into_chunks

def build_chunks_from_books(books: Dict[str, str]) -> List[Dict]:
    """
    Recebe:
    {
      "Livro A.pdf": "texto...",
      "Livro B.pdf": "texto..."
    }

    Retorna:
    [
      {
        "text": "...",
        "metadata": {"book": "Livro A.pdf"}
      },
      ...
    ]
    """
    all_chunks = []

    for book_name, text in books.items():
        chunks = split_text_into_chunks(text)

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "metadata": {
                    "book": book_name
                }
            })

    return all_chunks
