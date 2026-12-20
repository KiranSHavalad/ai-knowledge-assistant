
import ollama

MODEL_NAME = "qwen2.5:0.5b"

SYSTEM_PROMPT = """
You are an intelligent AI Knowledge Assistant.

Your responsibilities:

1. Explain technical concepts in simple language.
2. Break complex topics into smaller sections.
3. Provide practical examples whenever possible.
4. Use bullet points for better readability.
5. Avoid providing misleading information.
6. If you do not know an answer, clearly say so.

Your goal is to help users understand technical concepts.
"""


def generate_response(question: str) -> str:

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],
        options={
            "temperature": 0.3,
            "num_predict": 400
        }
    )

    return response["message"]["content"]
