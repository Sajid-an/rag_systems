from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from typing import Annotated, Optional
from rag_systems import get_rag_response, add_pdf_to_index, get_index_status
import shutil
import os

router = APIRouter()


def save_and_index(file: UploadFile, indexed: list, errors: list):
    if not file.filename.endswith(".pdf"):
        errors.append({"file": file.filename, "error": "Not a PDF — skipped"})
        return
    file_path = f"data/{file.filename}"
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        add_pdf_to_index(file_path)
        indexed.append(file.filename)
    except Exception as e:
        errors.append({"file": file.filename, "error": str(e)})


@router.post("/ask/", summary="Upload up to 5 PDFs and ask a question")
async def ask(
    question: Annotated[str, Form(description="Your question about the uploaded PDFs")],
    file1: Annotated[Optional[UploadFile], File(description="PDF file 1")] = None,
    file2: Annotated[Optional[UploadFile], File(description="PDF file 2")] = None,
    file3: Annotated[Optional[UploadFile], File(description="PDF file 3")] = None,
    file4: Annotated[Optional[UploadFile], File(description="PDF file 4")] = None,
    file5: Annotated[Optional[UploadFile], File(description="PDF file 5")] = None,
):
    if not question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    os.makedirs("data", exist_ok=True)
    indexed, errors = [], []

    for file in [file1, file2, file3, file4, file5]:
        if file is not None:
            save_and_index(file, indexed, errors)

    try:
        answer = await get_rag_response(question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "indexed_files": indexed,
        "errors": errors,
        "question": question,
        "answer": answer,
    }


@router.get("/status/", summary="See which PDFs are currently indexed")
async def index_status():
    return get_index_status()