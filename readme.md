# FastAPI RAG App (Beginner-Friendly)

A simple **Retrieval-Augmented Generation (RAG)** application built with **FastAPI** and **Ollama**.

This project is intentionally minimal and educational, designed to help you:
- Learn FastAPI fundamentals
- Understand RAG architecture
- Run LLMs locally using Ollama

---

## 🚀 What This App Does

1. Accepts a user question via an API endpoint
2. Retrieves relevant context from a small knowledge base
3. Augments the LLM prompt with retrieved context
4. Generates a grounded answer using a local LLM

This is **real RAG**, just without vector embeddings (yet).

---

## 🧠 What Is RAG?

**RAG (Retrieval-Augmented Generation)** combines:
- **Retrieval** → fetch relevant information
- **Generation** → produce an answer using an LLM

Instead of letting the model hallucinate, we **ground it in context**.

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **FastAPI**
- **Pydantic**
- **Ollama** (local LLM runtime)
- **LLaMA 3.2 (1B)** model

---

## 📁 Project Structure

fastapi_rag/
├── main.py          # FastAPI app + RAG logic
├── venv/            # Virtual environment (ignored by git)
├── .gitignore
└── README.md

---

## ⚙️ Setup Instructions

### 1️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate

2️⃣ Install Dependencies

pip install fastapi uvicorn ollama

3️⃣ Make Sure Ollama Is Running

Install Ollama from:
👉 https://ollama.com

Pull the model:

ollama pull llama3.2:1b


⸻

▶️ Run the App

uvicorn main:app --reload

Server will start at:

http://127.0.0.1:8000

Interactive docs:

http://127.0.0.1:8000/docs


⸻

🧪 Example Request

Request

POST /ask
{
  "prompt": "What is RAG?"
}

Response

{
  "answer": "RAG stands for Retrieval-Augmented Generation.",
  "context_used": "RAG stands for Retrieval-Augmented Generation."
}


⸻

🔍 Current Limitations (Intentional)
	•	Keyword-based retrieval (no embeddings yet)
	•	In-memory knowledge base
	•	Single endpoint
	•	Blocking LLM call

These are learning steps, not flaws.

⸻

🧩 Next Improvements (Roadmap)
	•	Add document chunking
	•	Use embeddings + FAISS/Chroma
	•	Async-safe Ollama calls
	•	Source citations
	•	Streaming responses
	•	Docker support

⸻

🎯 Learning Goals

This project is meant to help you:
	•	Transition from Django → FastAPI
	•	Understand RAG deeply (not magically)
	•	Build production-ready LLM APIs step by step

⸻

📜 License

MIT License — free to use, modify, and learn from.

---

## 3️⃣ What You Should Do Next

I strongly recommend **one** of these next steps:

1. 🔁 Replace keyword search with **FAISS**
2. 📄 Load real documents (PDF / Markdown)
3. ⚡ Make Ollama calls async-friendly
4. 🧠 Add embeddings using Ollama
5. 🧱 Refactor into a clean RAG architecture

👉 **Tell me which one you want**, and we’ll implement it cleanly together.