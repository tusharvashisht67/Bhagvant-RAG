import ollama

print("Connecting to Ollama...")

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": "Say hello in one sentence."
        }
    ]
)

print("Response received!")
print(response["message"]["content"])