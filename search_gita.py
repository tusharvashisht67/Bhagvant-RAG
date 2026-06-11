from sentence_transformers import SentenceTransformer
import pickle
import numpy as np
import faiss

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

index = faiss.read_index("gita_index.faiss")

with open("gita_chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

while True:
    query = input("\nAsk Krishna: ")

    if query.lower() == "exit":
        break

    query_embedding = model.encode([query])

    D, I = index.search(
        np.array(query_embedding).astype("float32"),
        3
    )

    print("\nTop Relevant Chunks:\n")

    for idx in I[0]:
        print(chunks[idx][:500])
        print("-" * 60)