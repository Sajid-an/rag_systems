# RAG Document Q&A System

A production-ready Retrieval-Augmented Generation (RAG) system that lets users upload PDF documents and ask questions about them in natural language. Built with LangChain, FAISS, and Groq's LLaMA 3.1.

---

## How It Works

1. Upload one or more PDF documents via the API
2. Documents are chunked, embedded, and stored in a FAISS vector store
3. Ask a question — the system retrieves the most relevant chunks
4. LLaMA 3.1 generates a context-grounded answer based on retrieved content

---

## Features

- Multi-PDF support — upload multiple documents, all merged into one searchable index
- Semantic search — finds relevant content by meaning, not just keywords
- Context-grounded answers — LLM only answers from retrieved document content
- Source tracking — responses include document name and page number references
- REST API — fully documented with Swagger UI at `/docs`
- Docker ready — containerized for easy deployment

---

## Tech Stack

- LangChain — RAG pipeline and document processing
- FAISS — local vector store for fast similarity search
- HuggingFace sentence-transformers (`multi-qa-MiniLM-L6-cos-v1`) — document embeddings
- Groq API (LLaMA 3.1 8B) — fast, free LLM for answer generation
- FastAPI — REST API backend
- Docker — containerized deployment

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload/` | Upload one or more PDFs to index |
| GET | `/query/` | Ask a question about uploaded documents |
| GET | `/files/` | List all indexed documents |

Full interactive docs at `/docs` when running.

---

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/rag-document-qa
cd rag-document-qa
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up API keys
Create a `.env` file:
```
GROQ_API_KEY=your_groq_key
```

Get your free key at https://console.groq.com

### 5. Run the API
```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to test the endpoints.

---

## Example Usage

**Upload a PDF:**
```bash
curl -X POST "http://localhost:8000/upload/" \
  -F "file=@your_document.pdf"
```

**Ask a question:**
```bash
curl "http://localhost:8000/query/?query=What+are+the+main+findings?"
```

---

## Live Demo

[Try it on HuggingFace Spaces](https://sanji02-rag-systems.hf.space/docs)

---

## Author

**Sajid Ahmed Ansari**
Master of IT (AI) · Macquarie University, Sydney
[LinkedIn](https://linkedin.com/in/sajidahmedansari)