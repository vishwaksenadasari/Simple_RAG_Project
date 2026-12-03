#client.create_collection()=used to create a collection
#models.PointStruct() is used to make the chunks into points which can be able to store in vector database
#client.upsert()
#client.query_points() which is used for searching in vectorDB



from qdrant_client import QdrantClient,models
from dotenv import load_dotenv
load_dotenv()
import os

client =QdrantClient(url=os.getenv("QDRANT_URL"))

COLLECTION_NAME="documents"
VECTOR_SIZE=1024

def create_collection():
    if client.collection_exists(COLLECTION_NAME):
        print("Collection already exists")
        return 
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            distance=models.Distance.COSINE,
            size=VECTOR_SIZE
        )
    )

    print("Collection created sucessfully")

def store_embeddings(embedded_chunks: list[dict]):
    if not embedded_chunks:
        return

    points=[]
    for chunk in embedded_chunks:
        point=models.PointStruct(
            id=chunk["chunk_id"],
            vector=chunk["embedding"],
            payload={
                "document_id":chunk["document_id"],
                "page_number":chunk["page_number"],
                "document_name":chunk["document_name"],
                "chunk_index":chunk["chunk_index"],
                "text":chunk["text"]
            }
        )
        points.append(point)

    client.upsert(
        collection_name= COLLECTION_NAME,
        points=points,
        wait=True
    )
    print(f"Successfully stored {len(points)} chunks")

def search_vectors(query_vector: list[float], top_k:int=3,document_id: str | None=None):
    
    query_filter=None
    if document_id:
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="document_id",
                    match=models.MatchValue(value=document_id)
                )
            ]
        )

    response=client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=query_filter,
        limit=top_k,
        with_payload=True,
        with_vectors=False
    )
    results=[]
    for point in response.points:
        results.append({
            "score":point.score,
            "document_id":point.payload["document_id"],
            "document_name":point.payload["document_name"],
            "page_number":point.payload["page_number"],
            "chunk_index":point.payload["chunk_index"],
            "text":point.payload["text"]
        })
    return results