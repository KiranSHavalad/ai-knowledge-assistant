from app.services.embedding_service import generate_embedding
from app.services.vector_store import search_chunks
from app.services.llm_service import generate_response


def generate_rag_response(question: str) -> dict:

    # Step 1: Convert question into embedding
    query_embedding = generate_embedding(question)

    # Step 2: Retrieve relevant document chunks
    retrieved_chunks = search_chunks(
        query_embedding=query_embedding,
        top_k=3,
        query_text=question
        )

    if not retrieved_chunks:
        return {
            "question": question,
            "answer": "No relevant documents were found.",
            "sources": []
        }

    # Step 3: Prepare context
    context_parts = []
    sources = []

    for chunk in retrieved_chunks:
        metadata = chunk["metadata"]

        context_parts.append(
            f"""
            Source: {metadata['filename']}
            Page: {metadata['page_number']}
            Content:
            {chunk['text']}
            """
        )

        sources.append({
            "filename": metadata["filename"],
            "page_number": metadata["page_number"],
            "distance": chunk["distance"]
        })

    context = "\n\n".join(context_parts)

    # Step 4: Build grounded prompt
    prompt = f"""
    You are a precise document-based AI assistant.

    Your task is to answer the user's question using ONLY
    the information available in the provided context.

    STRICT RULES:

    1. Never use external knowledge.
    2. Never invent facts, numbers, dates, or durations.
    3. Answer exactly what the user asks.
    4. Preserve the original meaning and numerical values.
    5. If the question asks about a specific activity,
    provide only that activity's information.
    6. If multiple activities are mentioned, distinguish them clearly.
    7. Keep the answer concise and easy to understand.
    8. If the answer is unavailable in the context,
    respond with:
    "The uploaded documents do not contain this information."

    SOURCE CITATIONS:

    - Cite the source page supporting your answer.
    - Use the citation format [Source 1, Page 2].
    - Only cite sources that support the answer.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """

    # Step 5: Generate answer using LLM
    answer = generate_response(prompt)

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }