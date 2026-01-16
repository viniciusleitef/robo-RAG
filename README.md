# 🤖 Projeto RAG com Livros (FAISS + Embeddings)

Este projeto implementa um **sistema RAG (Retrieval-Augmented Generation)** que permite fazer perguntas em linguagem natural sobre um conjunto de livros em PDF.

O sistema funciona em duas etapas principais:

1. **Busca semântica** nos livros (embeddings + FAISS)
2. **Geração de resposta** usando uma LLM com base nos trechos encontrados

---

## 📁 Estrutura do Projeto

```
robo-rag/
│
├── data/
│   └── livros/           # PDFs que serão indexados
│
├── rag/
│   ├── pdf_loader.py    # Leitura dos PDFs
│   ├── chunk_builder.py # Quebra dos textos em chunks
│   ├── embeddings.py    # Geração de embeddings
│   ├── vector_store.py  # FAISS (criar, salvar e carregar)
│   ├── prompt.py        # Prompt do RAG
│   └── rag_pipeline.py  # Pipeline de pergunta e resposta
│
├── scripts/
│   ├── test_search.py   # Teste de busca semântica (CRIA o banco)
│   ├── chat.py          # Chat final com LLM
│   └── inspect_chunks.py
│
├── vector_store/        # Criado automaticamente (FAISS + chunks)
│   ├── index.faiss
│   └── chunks.pkl
│
├── requirements.txt
└── README.md
```

---

## 🧠 Como o sistema funciona (resumo)

1. Os PDFs são lidos
2. O texto é dividido em **chunks**
3. Cada chunk vira um **embedding vetorial**
4. Os vetores são armazenados no **FAISS**
5. Quando o usuário faz uma pergunta:

   * A pergunta vira embedding
   * O FAISS retorna os chunks mais similares
   * A LLM responde usando apenas esses trechos

---

## ⚙️ Requisitos

* Python 3.10 ou superior
* Ambiente virtual (recomendado)

---

## 📦 Instalação

### 1️⃣ Criar e ativar o ambiente virtual

```bash
python -m venv env
```

**Windows:**

```bash
env\Scripts\activate
```

**Linux / Mac:**

```bash
source env/bin/activate
```

---

### 2️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 📚 Passo 1 — Criar a base de dados (Vector Store)

⚠️ **Este passo é obrigatório na primeira execução**

O script abaixo:

* Lê todos os PDFs em `data/livros` (Adicione os PDFs nesse diretório)
* Cria os chunks
* Gera os embeddings
* Salva o FAISS em `vector_store/`

```bash
python -m scripts.test_search
```

Quando aparecer a pergunta, você pode digitar qualquer coisa ou `sair`.

Se tudo deu certo, a pasta `vector_store/` será criada automaticamente.

📌 **Importante:**

* Se você alterar o `chunk_size`, `chunk_overlap` ou o modelo de embedding,
  apague a pasta `vector_store` e rode esse comando novamente.

---

## 💬 Passo 2 — Rodar o chat com a LLM

Após a base estar criada, execute:

```bash
python -m scripts.chat
```

Você verá algo como:

```
🤖 RAG com livros (digite 'sair' para encerrar)
❓ Pergunta:
```

Digite perguntas sobre o conteúdo dos livros.

---

## 🔍 Script de teste de busca (opcional)

Para **ver apenas os trechos encontrados**, sem usar a LLM:

```bash
python -m scripts.test_search
```

Esse modo é útil para:

* Avaliar se os chunks estão bons
* Ver scores de similaridade
* Ajustar `chunk_size` e `chunk_overlap`

---

## 🧪 Dicas importantes

* O sistema **não faz busca literal**, e sim **semântica**
* Nem sempre o texto retornado será idêntico à pergunta
* Perguntas muito longas ou muito específicas podem exigir:

  * chunks menores
  * overlap maior
  * melhor prompt

---

## 🚀 Próximos aprimoramentos (opcional)

* Rerank com cross-encoder
* Filtro por score mínimo
* Citação automática de trechos
* Interface web

---

## 📌 Observação final

Este projeto **não "aprende" os livros** como uma LLM treinada.
Ele apenas **recupera trechos relevantes** e usa a LLM para responder com base neles.

Isso é o funcionamento esperado de um sistema RAG.

---
