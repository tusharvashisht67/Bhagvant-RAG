with open("bhagavad_gita_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunk_size = 1000

chunks = []

for i in range(0, len(text), chunk_size):
    chunks.append(text[i:i + chunk_size])

with open("chunks.txt", "w", encoding="utf-8") as f:
    for idx, chunk in enumerate(chunks):
        f.write(f"\n--- CHUNK {idx} ---\n")
        f.write(chunk)

print(f"Created {len(chunks)} chunks")