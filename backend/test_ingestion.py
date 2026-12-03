from app.services.ingestion import process_pdf
from app.services.embeddings import embed_documents

document= process_pdf("test.pdf","sample_documents/test.pdf")

chunks=document["chunks"]

print("Document Id:",document["document_id"])
print("Total Pages:",document["total_pages"])
print("Total Chunks:",document["total_chunks"])

embedded_chunks = embed_documents(chunks)
print("\nEmbedding generation completed!")

print("Total Embedded chunks=",len(embedded_chunks))

for chunk in embedded_chunks[:3]:
    print("\n-----------")
    print("Page:",chunk["page_number"])
    print("Chunk:",chunk["chunk_id"])
    print("Text:",chunk["text"][:100])
    print("Embedding dimensions:",len(chunk["embedding"]))
    print("First 5 vales of embedding:",chunk["embedding"][:5])