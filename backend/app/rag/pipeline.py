from app.services.ingestion import process_pdf
from app.services.embeddings import embed_documents,embed_query
from app.services.vector_store import store_embeddings,create_collection,search_vectors
from app.services.llm import generate_response


def ingest_document(document_name: str, file_path: str):
    #process the document
    print("Processing the documents....")
    document = process_pdf(document_name,file_path)
    chunks=document["chunks"]
    if not chunks:
        raise ValueError("No text could be extracted from pdf")
    #embedding the chunk
    print("Embeddings the chunks....")
    embedded_chunks=embed_documents(chunks)
    print("Storing the chunks in the VectorDB....")
    create_collection()
    store_embeddings(embedded_chunks)

    return {
        "document_id":document["document_id"],
        "document_name":document["document_name"],
        "total_pages":document["total_pages"],
        "total_chunks":len(chunks)
    }

def answer_question(question: str, document_id: str | None=None):
    print("Processing Question....")
    query_vector=embed_query(question)
    print("Retriveing chunks....")
    retrived_chunks=search_vectors(query_vector,top_k=3,document_id=document_id)
    sources=[]
    for index,chunk in enumerate(retrived_chunks):
        sources.append({
            "document_name":chunk["document_name"],
            "page_number":chunk["page_number"],
            "chunk_index":chunk["chunk_index"],
            "score":chunk["score"],
            "text":chunk["text"][:300]
        })
    print("Generating the response....")
    answer = generate_response(question, retrived_chunks)
    return {
        "answer":answer,
        "sources":sources
    }