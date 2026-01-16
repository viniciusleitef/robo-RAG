import subprocess

def call_llm(prompt: str) -> str:
    """
    Chama o modelo local via Ollama
    """
    result = subprocess.run(
        ["ollama", "run", "llama3.1:8b"],
        input=prompt,
        text=True,
        encoding="utf-8",
        capture_output=True
    )

    return result.stdout.strip()
