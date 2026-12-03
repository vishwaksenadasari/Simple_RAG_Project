from fastapi import APIRouter,HTTPException
from app.schemas import ChatRequest,ChatResponse
from app.rag.pipeline import answer_question

router =APIRouter(
    prefix="/api",
    tags=["Chat"]
)

@router.post("/chat",response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        result= answer_question(question=request.question,document_id=request.document_id)
        return result
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )