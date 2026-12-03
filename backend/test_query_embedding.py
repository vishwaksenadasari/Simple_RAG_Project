from app.services.embeddings import embed_query

question="what is the unit 1 syllabus of matrices and calculus"
embedding=embed_query(question)

print("User Question:",question)
print("Embedding Dimensions:",len(embedding))
print("Embeddings:",embedding[:5])