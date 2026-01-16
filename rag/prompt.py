def build_rag_prompt(question: str, chunks: list[dict]) -> str:
    context_text = ""

    for i, chunk in enumerate(chunks, 1):
        book = chunk["metadata"]["book"]
        text = chunk["text"]

        context_text += (
            f"[Trecho {i}]\n"
            f"Livro: {book}\n"
            f"{text}\n\n"
        )

    prompt = f"""
Você é um assistente educacional estritamente baseado em contexto.

REGRAS OBRIGATÓRIAS:
- Use SOMENTE informações presentes nos trechos.
- NÃO use conhecimento externo.
- NÃO complemente com definições gerais.
- NÃO invente ou deduza.
- Se os trechos NÃO contiverem uma definição direta da pergunta,
  responda APENAS:
  "Não encontrei uma definição clara nos livros fornecidos."


Se a resposta existir, responda de forma objetiva e didática.

Ao final, liste o(s) livro(s) utilizados.

====================
CONTEXTO:
{context_text}
====================

PERGUNTA:
{question}

RESPOSTA:
"""

    return prompt.strip()
