from sentence_transformers import SentenceTransformer
import pickle

# Embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Load Gita text
with open(
    "bhagavad_gita_text.txt",
    "r",
    encoding="utf-8"
) as f:
    text = f.read()

print("Characters in file:", len(text))

# Chunk settings
chunk_size = 1000

# Unwanted content filter
bad_words = [
    "copyright",
    "all rights reserved",
    "other books",
    "collier books",
    "publisher",
    "contents",
    "table of contents"
]

chunks = []

for i in range(0, len(text), chunk_size):

    chunk = text[i:i + chunk_size]

    chunk_lower = chunk.lower()

    # Skip unwanted chunks
    if any(word in chunk_lower for word in bad_words):
        continue

    chunks.append(chunk)

print("Filtered Chunks:", len(chunks))

# Create embeddings
embeddings = model.encode(
    chunks,
    show_progress_bar=True
)

# Save chunks
with open("gita_chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

# Save embeddings
with open("gita_embeddings.pkl", "wb") as f:
    pickle.dump(embeddings, f)

print("Embeddings saved successfully!")
print("Chunks:", len(chunks))
print("Embeddings:", len(embeddings))