"""Local-only portfolio retrieval API. Cloud deployment is a separate project."""
import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag import get_response

logger = logging.getLogger(__name__)
app = FastAPI(title="Local Portfolio RAG Prototype")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://amitr2k11.github.io", "http://localhost:5500", "http://127.0.0.1:5500"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class Query(BaseModel):
    question: str


@app.post("/chat")
def chat(query: Query):
    question = query.question.strip()
    if not question or len(question) > 1000:
        raise HTTPException(400, "Question must have 1–1000 characters.")
    try:
        answer = get_response(question)
        return {"answer": answer}
    except Exception:
        logger.error("Local retrieval or model request failed")
        raise HTTPException(503, "Local Ollama assistant unavailable.")


@app.get("/")
def root():
    return {"status": "running", "deployment": "local prototype"}
