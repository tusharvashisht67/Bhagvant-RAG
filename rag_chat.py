from sentence_transformers import SentenceTransformer
import pickle
import numpy as np
import faiss
import ollama

# Load embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Load FAISS index
index = faiss.read_index("gita_index.faiss")

# Load chunks
with open("gita_chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print("\nBhagavad Gita RAG Chatbot")
print("Type 'exit' to quit.\n")

while True:

    query = input("Ask Krishna: ")

    if query.lower() == "exit":
        break

    # Convert query to embedding
    query_embedding = model.encode([query])

    # Search top 5 relevant chunks
    D, I = index.search(
        np.array(query_embedding).astype("float32"),
        5
    )

    # Build context
    context = "\n\n".join(
        [chunks[idx] for idx in I[0]]
    )

    print("\n" + "=" * 60)
    print("Retrieved Context:")
    print("=" * 60)
    print(context[:1500])  # first 1500 chars only
    print("=" * 60)

    # Send to Ollama
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
You are an expert Bhagavad Gita assistant.

Answer ONLY using the context below.

If the answer is not present in the context,
say:
"I could not find this information in the provided Bhagavad Gita context."

Context:
{context}

Question:
{query}
"""
            }
        ]
    )

    print("\nAI Answer:\n")
    print(response["message"]["content"])
    print("\n" + "-" * 60)