from pathlib import Path
from uuid import uuid4
from fastapi.concurrency import run_in_threadpool

from fastapi import APIRouter, HTTPException, UploadFile, File

from app.rag.pipeline import ingest_document
from app.schemas import DocumentResponse

router=APIRouter(
    prefix="/upload",
    tags=["Documents"]
)

UPLOAD_DIR=Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("",response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )
    content= await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded File is empty"
        )
    if len(content)>20*1024*1024:
        HTTPException(
            status_code=413,
            detail="Max file size is 20MB"
        )
    temp_path=UPLOAD_DIR/f"{uuid4()}.pdf"
    try:
        temp_path.write_bytes(content)
        result=await run_in_threadpool(
            ingest_document,
            Path(file.filename).name,
            str(temp_path)
        )

        return {
            **result,
            "status":"success"
        }
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
    finally:
        if temp_path.exists():
            temp_path.unlink()
        await file.close()