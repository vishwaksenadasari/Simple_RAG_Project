from app.services.llm import generate_response
from app.services.embeddings import embed_query
from app.services.vector_store import search_vectors

question="What is the unit 1 syllabus of matrices and calculus"

print("processing question....")
query_vector=embed_query(question)

print("retrieving the chunks....")
retrived_chunks=search_vectors(query_vector,top_k=3)

print("generating the response....")
output=generate_response(question,retrived_chunks)

print("Question:",question)
print("\nGemini Answer")
print(output)