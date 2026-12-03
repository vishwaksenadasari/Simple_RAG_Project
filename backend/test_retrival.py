from app.services.embeddings import embed_query
from app.services.vector_store import search_vectors

question="what is the syllabus of unit 1 in matrices and calculus"

embed_question = embed_query(question)

results=search_vectors(embed_question,top_k=3)

print("Question:",question)
for index,result in enumerate(results):
    print("\n-------")
    print("Result:",index+1)
    print("Score:",result["score"])
    print("Document:",result["document_name"])
    print("Page:",result["page_number"])
    print("Chunk:",result["chunk_index"])
    print("Text:",result["text"])