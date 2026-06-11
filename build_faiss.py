import pickle
import faiss
import numpy as np

with open("gita_embeddings.pkl", "rb") as f:
    embeddings = pickle.load(f)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

faiss.write_index(index, "gita_index.faiss")

print("FAISS index created!")
print("Vectors:", index.ntotal)