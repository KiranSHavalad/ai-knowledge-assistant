
import chromadb
import uuid
import re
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


def search_chunks(
    query_embedding: list[float],
    top_k: int = 3,
    query_text: str = ""
) -> list[dict]:

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    # Step 1: Retrieve a wider candidate set.
    # This gives the reranker more opportunities to find relevant chunks.
    candidate_k = min(max(top_k * 3, 10), total_chunks)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=candidate_k,
        include=["documents", "metadatas", "distances"]
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    # Step 2: Extract meaningful query keywords.
    stop_words = {
        "how", "what", "when", "where", "is",
        "the", "a", "an", "for", "to", "of",
        "should", "i", "my", "much", "do",
        "does", "and", "in", "on", "are"
    }

    query_tokens = {
        token
        for token in re.findall(
            r"[a-z0-9]+(?:/[a-z0-9]+)*",
            query_text.lower()
        )
        if token not in stop_words
    }

    reranked = []

    # Step 3: Calculate relevance scores.
    for index, document in enumerate(documents):

        # ChromaDB cosine distance = 1 - cosine similarity.
        similarity = 1 - distances[index]

        # Convert cosine similarity from [-1, 1] to [0, 1].
        semantic_score = max(
            0.0,
            min(1.0, (similarity + 1) / 2)
        )

        document_tokens = set(
            re.findall(
                r"[a-z0-9]+(?:/[a-z0-9]+)*",
                document.lower()
            )
        )

        # Keyword coverage.
        if query_tokens:
            keyword_score = (
                len(query_tokens & document_tokens)
                / len(query_tokens)
            )
        else:
            keyword_score = 0.0

        # Step 4: Combine semantic and keyword relevance.
        final_score = (
            0.35 * semantic_score
            + 0.65 * keyword_score
        )

        reranked.append({
            "text": document,
            "metadata": metadatas[index],
            "distance": distances[index],
            "semantic_score": semantic_score,
            "keyword_score": keyword_score,
            "rerank_score": final_score
        })

    # Step 5: Return the most relevant chunks.
    reranked.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return reranked[:top_k]
