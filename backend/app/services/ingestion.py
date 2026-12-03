import uuid
from app.services.document_loader import extract_text_from_pdf
from app.services.chuncking import create_chunks

def process_pdf(document_name: str, file_path: str):

    document_id= str(uuid.uuid4())

    all_chunks=[]

    pages=extract_text_from_pdf(file_path)

    for page in pages:
        chunks=create_chunks(page["text"])
        for index,chunk in enumerate(chunks):
            all_chunks.append({
                "chunk_id": str(uuid.uuid4()),
                "document_id":document_id,
                "document_name":document_name,
                "page_number":page["page_number"],
                "chunk_index":index,
                "text":chunk
            })

    return {
        "document_id":document_id,
        "document_name":document_name,
        "total_pages":len(pages),
        "total_chunks":len(all_chunks),
        "chunks":all_chunks
    }