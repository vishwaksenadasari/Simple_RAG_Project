from pydantic import BaseModel,Field

class ChatRequest(BaseModel):
    question: str = Field(min_length=1,max_length=500)
    document_id: str | None=None

class SourceResponse(BaseModel):
    document_name: str
    page_number:int
    chunk_index: int
    score: float
    text: str

class ChatResponse(BaseModel):
    answer:str
    sources: list[SourceResponse]

class DocumentResponse(BaseModel):
    document_id:str
    document_name: str
    total_pages:int
    total_chunks:int
    status:str