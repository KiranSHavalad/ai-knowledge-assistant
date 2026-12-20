
import ollama

EMBEDDING_MODEL = "all-minilm"


def generate_embedding(text: str) -> list[float]:

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response["embeddings"][0]


def generate_embeddings(texts: list[str]) -> list[list[float]]:

    if not texts:
        return []

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=texts
    )

    return response["embeddings"]
