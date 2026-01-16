from rag.vector_store import load_faiss_index
from rag.search import search_in_book
from rag.prompt import build_prompt
from rag.llm import call_llm

BOOK_NAME = "Livro JK - Vol01"
INDEX_PATH = f"data/faiss_indexes/{BOOK_NAME}"

index, texts = load_faiss_index(INDEX_PATH)

while True:
    question = input("\n❓ Pergunta (ou 'sair'): ")

    if question.lower() == "sair":
        break

    chunks = search_in_book(index, texts, question, top_k=5)

    prompt = build_prompt(chunks, question)

    answer = call_llm(prompt)

    print("\n🤖 Resposta da IA:\n")
    print(answer)
