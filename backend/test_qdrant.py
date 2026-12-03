from app.services.ingestion import process_pdf
from app.services.embeddings import embed_documents
from app.services.vector_store import create_collection,store_embeddings

#process and chunk the document
document=process_pdf("test.pdf","sample_documents/test.pdf")

chunks=document["chunks"]
print("Total chunks:",len(chunks))

#embed the chunks
embeded_chunks=embed_documents(chunks)
print("Document embeded successsfully")

#store the embeddings in vectorDB
create_collection()

store_embeddings(embeded_chunks)

print("\nDocument Stored Successfully")
print("Document ID:",document["document_id"])