import os
import voyageai
from dotenv import load_dotenv

load_dotenv()
MODEL=os.getenv("VOYAGE_MODEL","voyage-4-lite")
BATCH_SIZE=64

client=voyageai.Client()

def embed_documents(chunks: list[dict])->list[dict]:
    """
        Generate Embeddings for documents text
    """
    if not chunks:
        return []
    texts=[chunk["text"] for chunk in chunks]
    results=[]
    for start in range(0,len(texts),BATCH_SIZE):
        batch_texts= texts[start:start+BATCH_SIZE]
        response = client.embed(
                texts=batch_texts,
                model=MODEL,
                input_type="document"
            )

    embeddings=response.embeddings

    for i,embedding in enumerate(embeddings):
        chunk=chunks[start+i].copy()
        chunk["embedding"]=embedding
        results.append(chunk)

    return results

def embed_query(question: str)-> list[float]:
    """
        Generate user's question embedding
    """
    if not question:
        raise ValueError("question cannot be empty")
    response=client.embed(
        texts=[question],
        model=MODEL,
        input_type="query"
    )

    return response.embeddings[0]