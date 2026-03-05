from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from src.db.models import Chunk
from src.db.session import get_db
import os
from dotenv import load_dotenv

load_dotenv()

# ── setup ─────────────────────────────────────────────────────
embeddings = OpenAIEmbeddings(
    model   = "text-embedding-3-small",
    api_key = os.getenv("OPENAI_API_KEY")
)

client = QdrantClient(path="data/qdrant")  # local storage

COLLECTION = "chunks"


def init_qdrant():
    # create collection if it doesn't exist
    collections = [c.name for c in client.get_collections().collections]

    if COLLECTION not in collections:
        client.create_collection(
            collection_name = COLLECTION,
            vectors_config  = VectorParams(
                size     = 1536,   # must match embedding model dimensions
                distance = Distance.COSINE
            )
        )
        print("✅ Qdrant collection created")


def embed_chunks():
    init_qdrant()

    with get_db() as db:
        chunks = db.query(Chunk).filter(Chunk.is_embedded == True).all()
        print(f"📦 Embedding {len(chunks)} chunks...")

        # build langchain documents
        from langchain_core.documents import Document

        docs = [
            Document(
                page_content = chunk.content,
                metadata     = {
                    "chunk_id" : chunk.id,
                    "file_name": chunk.file_name,
                    "page_num" : chunk.page_num,
                }
            )
            for chunk in chunks
        ]

        # embed and store in qdrant in one step
        vector_store = QdrantVectorStore(
            client          = client,
            collection_name = COLLECTION,
            embedding       = embeddings
        )
        vector_store.add_documents(docs)

        # mark as embedded in SQLite
        for chunk in chunks:
            chunk.is_embedded = True
        db.commit()

        print(f"✅ Done: {len(chunks)} chunks embedded in Qdrant")


# add this at the bottom of embedder.py
if __name__ == "__main__":
    try:
        embed_chunks()
    finally:
        client.close()  # ← explicitly close before Python shuts down