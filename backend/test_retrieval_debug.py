
from app.services.embedding_service import generate_embedding
from app.services.vector_store import search_chunks


QUESTIONS = [
    "How much time is allocated for AI/ML learning?",
    "How much time is allocated for weekday DSA?",
    "How much time is allocated for daily recap?",
    "What is the focus of Months 3–4?",
    "What is the focus of Month 7?"
]


for question in QUESTIONS:

    print("\n" + "=" * 80)
    print("QUESTION:", question)
    print("=" * 80)

    query_embedding = generate_embedding(question)

    results = search_chunks(
        query_embedding=query_embedding,
        top_k=3,
        query_text=question
    )

    for index, result in enumerate(results, start=1):

        print(f"\n--- RESULT {index} ---")
        print("Page:", result["metadata"]["page_number"])
        print("Distance:", round(result["distance"], 4))
        print("Rerank score:", round(result["rerank_score"], 4))
        print("Retrieved content:")
        print(result["text"])

