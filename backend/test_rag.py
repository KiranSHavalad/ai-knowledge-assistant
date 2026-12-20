from app.services.rag_service import generate_rag_response

question = "How much time should I spend learning every weekday?"

result = generate_rag_response(question)

print("\nQuestion:")
print(result["question"])

print("\nAI Answer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(
        f"File: {source['filename']} | "
        f"Page: {source['page_number']} | "
        f"Distance: {source['distance']:.4f}"
    )