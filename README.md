# Local RAG Portfolio Assistant — FastAPI, FAISS & Ollama

**Local prototype.** For the current cloud-backed recruiter assistant, see [portfolio-chatbot-cloud](https://github.com/amitr2k11/portfolio-chatbot-cloud) and [live portfolio](https://amitr2k11.github.io/amit/).

## Problem and approach

Enable recruiters to ask natural-language questions about a portfolio and receive answers grounded in a curated profile rather than a generic model response.

```mermaid
flowchart LR
  Q[Question] --> A[FastAPI /chat]
  A --> R[FAISS retrieval]
  R --> L[Ollama local LLM]
  L --> A
```

The local pipeline reads `Data/profile.txt`, splits text, embeds it with `nomic-embed-text`, creates a FAISS vector store and generates a response using `phi3`.

## Run locally

Install [Ollama](https://ollama.com/), then:

```bash
ollama pull phi3
ollama pull nomic-embed-text
pip install -r requirements.txt
uvicorn app:app --reload
```

API: `POST /chat`, JSON `{"question":"What is this portfolio project?"}`. Interactive docs: `http://127.0.0.1:8000/docs`. The repository is a prototype with older dependency pins; validate dependency compatibility in a clean environment. The profile file is a historical snapshot, not the current source of career facts.

## Product considerations
Grounded responses, relevance, response time, and fallback when information is unavailable. Local Ollama must be running. This version is not the public production endpoint and no uptime or measured accuracy is claimed.
