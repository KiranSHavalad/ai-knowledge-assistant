
import ollama

MODEL_NAME = "qwen2.5:0.5b"


def ask_ai(question: str) -> str:
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":
    question = input("Ask your AI assistant: ")

    answer = ask_ai(question)

    print("\nAI Response:")
    print(answer)
