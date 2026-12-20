from app.services.embedding_service import generate_embedding
from app.services.vector_store import search_chunks

question = "How much time should I spend learning every weekday?"

query_embedding = generate_embedding(question)

results = search_chunks(
    query_embedding=query_embedding,
    top_k=3,
    query_text=question
)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Distance:", result["distance"])
    print("Rerank score:", result["rerank_score"])
    print("Page:", result["metadata"]["page_number"])
    print("Content:")
    print(result["text"])