from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Documents
docs = [
    "Krishna teaches duty",
    "Bhagavad Gita explains karma yoga",
    "Cars need fuel to run",
    "Python is a programming language"
]

# Create embeddings
embeddings = model.encode(docs)

# FAISS needs float32
embeddings = np.array(embeddings).astype("float32")

# Dimension
dimension = embeddings.shape[1]

# Create index
index = faiss.IndexFlatL2(dimension)

# Add embeddings
index.add(embeddings)

print("Total Documents in Index:", index.ntotal)

# Query
query = "What does Krishna teach?"

query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype("float32")

# Search top 2
distances, indices = index.search(query_embedding, k=2)

print("\nTop Matches:\n")

for i in indices[0]:
    print(docs[i])