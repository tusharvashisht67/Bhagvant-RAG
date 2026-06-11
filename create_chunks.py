import pickle

# Load extracted text
with open(
    "bhagavad_gita_text.txt",
    "r",
    encoding="utf-8"
) as f:
    text = f.read()

# Chunk size
chunk_size = 1000

# Filter keywords
bad_words = [
    "copyright",
    "all rights reserved",
    "other books",
    "collier books",
    "publisher",
    "contents"
]

chunks = []

for i in range(0, len(text), chunk_size):

    chunk = text[i:i + chunk_size]

    chunk_lower = chunk.lower()

    if any(word in chunk_lower for word in bad_words):
        continue

    chunks.append(chunk)

print("Total Chunks:", len(chunks))

# Save chunks
with open("gita_chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("gita_chunks.pkl created successfully!")