from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import ollama

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load documents
with open("docs.txt", "r", encoding="utf-8") as f:
    docs = [line.strip() for line in f if line.strip()]

# Create embeddings
embeddings = model.encode(docs)

# Convert to float32
embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Add vectors to index
index.add(embeddings)

print(f"Loaded {index.ntotal} documents into FAISS")

while True:
    query = input("\nAsk a question (or type exit): ")

    if query.lower() == "exit":
        break

    # Query embedding
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    # Retrieve Top 3 docs
    distances, indices = index.search(query_embedding, k=3)

    retrieved_docs = [docs[i] for i in indices[0]]

    context = "\n".join(retrieved_docs)

    print("\nRetrieved Context:")
    print(context)

    # Send context to Llama3
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Use ONLY the context below.

Context:
{context}

Question:
{query}

Answer:
"""
            }
        ]
    )

    print("\nAI Answer:")
    print(response["message"]["content"])