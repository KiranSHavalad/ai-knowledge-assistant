
import ollama

MODEL_NAME = "qwen2.5:0.5b"

messages = [
    {
        "role": "system",
        "content": """
        You are an AI technical tutor.

        Explain every concept using this structure:
        1. Definition
        2. How it works
        3. Practical example
        4. Key takeaway
        """
    },
    {
        "role": "user",
        "content": "What is an API?"
    },
    {
        "role": "assistant",
        "content": """
        Definition:
        An API allows two software applications to communicate.

        How it works:
        One application sends a request and another returns a response.

        Practical example:
        A weather application uses an API to retrieve weather information.

        Key takeaway:
        An API acts as a communication bridge between applications.
        """
    },
    {
        "role": "user",
        "content": "What is a vector database?"
    }
]

response = ollama.chat(
    model=MODEL_NAME,
    messages=messages,
    options={
        "temperature": 0.3,
        "num_predict": 400
    }
)

print(response["message"]["content"])
