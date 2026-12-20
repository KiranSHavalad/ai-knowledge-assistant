
import chromadb
import uuid

from pathlib import Path


# Persistent storage location
BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_PATH = BASE_DIR / "chroma_db"

# Initialize ChromaDB
client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

# Create or retrieve collection
collection = client.get_or_create_collection(
    name="knowledge_documents",
    metadata={
        "hnsw:space": "cosine"
    }
)


def store_chunks(
    filename: str,
    chunks: list[dict],
    embeddings: list[list[float]]
) -> dict:

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks and embeddings must match"
        )

    if not chunks:
        raise ValueError("No chunks available to store")

    document_id = str(uuid.uuid4())

    ids = []
    documents = []
    metadatas = []

    for index, chunk in enumerate(chunks):

        ids.append(f"{document_id}_{index}")

        documents.append(chunk["text"])

        metadatas.append({
            "document_id": document_id,
            "filename": filename,
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"]
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "document_id": document_id,
        "stored_chunks": len(chunks)
    }


def get_collection_count() -> int:

    return collection.count()
