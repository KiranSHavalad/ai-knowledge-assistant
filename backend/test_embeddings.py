
import math

from app.services.embedding_service import generate_embeddings


sentences = [
    "Artificial Intelligence helps machines perform intelligent tasks.",
    "AI enables computers to perform tasks that normally require human intelligence.",
    "I enjoy eating pizza and burgers."
]


embeddings = generate_embeddings(sentences)


def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


similarity_1 = cosine_similarity(
    embeddings[0],
    embeddings[1]
)

similarity_2 = cosine_similarity(
    embeddings[0],
    embeddings[2]
)


print("Embedding dimensions:", len(embeddings[0]))

print("\nSimilarity between related sentences:")
print(round(similarity_1, 4))

print("\nSimilarity between unrelated sentences:")
print(round(similarity_2, 4))
