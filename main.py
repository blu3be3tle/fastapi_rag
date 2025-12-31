from fastapi import FastAPI
from pydantic import BaseModel
import ollama

app = FastAPI()


KNOWLEDGE_BASE = [
    "FastAPI is a modern web framework for building APIs with Python 3.8+.",
    "The lead developer of FastAPI is Tiangolo.",
    "RAG stands for Retrieval-Augmented Generation.",
    "Ollama allows you to run open-source LLMs locally on your machine."
]


class QueryRequest(BaseModel):
    prompt: str


@app.post("/ask")
async def ask_rag(request: QueryRequest):
    # STEP 1: Simple Retrieval (In a real app, this uses Vector Search)
    # We find the sentence that mentions the user's keywords
    context = ""
    for info in KNOWLEDGE_BASE:
        if any(word in info.lower() for word in request.prompt.lower().split()):
            context += info + " "

    # STEP 2: The "Augmented" Prompt
    # This is the secret sauce. We tell the LLM to use the context.
    system_prompt = f"""
    Use the following pieces of context to answer the user's question.
    If you don't know the answer based on the context, say you don't know.

    Context: {context}
    """

    response = ollama.generate(
        model='llama3.2:1b',
        system=system_prompt,
        prompt=request.prompt
    )

    return {
        "answer": response['response'],
        "context_used": context
    }
