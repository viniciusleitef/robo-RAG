from rag.rag_pipeline import answer_question

def chat():
    print("🤖 RAG com livros (digite 'sair' para encerrar)\n")

    while True:
        question = input("❓ Pergunta: ")

        if question.lower() == "sair":
            break

        print("\n🤖 Resposta:\n")
        response = answer_question(question)
        print(response)
        print("\n" + "-" * 80 + "\n")


if __name__ == "__main__":
    chat()
