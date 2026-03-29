from dotenv import load_dotenv
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
)

embeddings = HuggingFaceEmbeddings(model_name="multi-qa-MiniLM-L6-cos-v1")

vector_store = None
indexed_files: list[str] = []


def add_pdf_to_index(pdf_path: str):
    global vector_store

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    if vector_store is None:
        vector_store = FAISS.from_documents(chunks, embeddings)
    else:
        new_store = FAISS.from_documents(chunks, embeddings)
        vector_store.merge_from(new_store)

    filename = os.path.basename(pdf_path)
    if filename not in indexed_files:
        indexed_files.append(filename)
    print(f"[RAG] Indexed: {filename}  (total: {len(indexed_files)})")


def get_retriever():
    if vector_store is None:
        return None
    return vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 5})


def get_index_status() -> dict:
    return {
        "total_pdfs_indexed": len(indexed_files),
        "indexed_files": indexed_files,
        "index_ready": vector_store is not None,
    }


async def get_rag_response(query: str) -> str:
    retriever = get_retriever()
    if retriever is None:
        raise Exception("No PDFs uploaded yet. Please upload via /upload/ or /upload-multiple/")

    retrieved_docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in retrieved_docs])
    prompt = (
        "You are a helpful assistant. Use only the context below to answer the question. "
        "If the answer is not in the context, say so.\n\n"
        f"Context:\n{context}\n\nQuestion: {query}"
    )
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content


# auto-load any PDFs already in data/ on startup
os.makedirs("data", exist_ok=True)
for _filename in os.listdir("data"):
    if _filename.endswith(".pdf"):
        add_pdf_to_index(f"data/{_filename}")