
import ollama


MODEL_NAME = "qwen2.5:0.5b"


SYSTEM_PROMPT = """
You are a helpful AI knowledge assistant.

Your responsibilities:
1. Explain technical concepts clearly.
2. Use simple language.
3. Provide examples whenever useful.
4. Structure complex explanations using headings and bullet points.
5. If you are uncertain, clearly mention it.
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
        ]
    )

    return response["message"]["content"]
