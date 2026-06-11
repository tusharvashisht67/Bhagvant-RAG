from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

s1 = "Krishna teaches duty"
s2 = "Krishna teaches responsibility"
s3 = "I bought a new car"

emb1 = model.encode(s1)
emb2 = model.encode(s2)
emb3 = model.encode(s3)

print("s1 vs s2:",
      cosine_similarity([emb1],[emb2]))

print("s1 vs s3:",
      cosine_similarity([emb1],[emb3]))