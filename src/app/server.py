"""FastAPI server for chatbot."""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Chatbot RAG API")


class Question(BaseModel):
    """Question request model."""

    text: str


class Answer(BaseModel):
    """Answer response model."""

    text: str
    sources: list[dict]


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/ask", response_model=Answer)
async def ask_question(question: Question) -> Answer:
    """Process a question and return an answer with sources.

    Args:
        question: Question model with text

    Returns:
        Answer: Answer model with response text and sources

    """
    ...
