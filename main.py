from fastapi import FastAPI
from endpoints import router

app = FastAPI(
    title="PDF RAG API",
    description="Upload PDFs and query them with an LLM-powered RAG pipeline.",
    version="1.0.0",
)

app.include_router(router)

@app.get("/", tags=["health"])
async def root():
    return {"status": "ok", "docs": "/docs"}