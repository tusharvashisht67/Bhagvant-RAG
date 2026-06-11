from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Krishna teaches us to perform our duty.",
    "The Bhagavad Gita explains karma yoga.",
    "Cars need fuel to run.",
    "Python is a programming language."
]

query = "What does Krishna say about responsibility?"

query_embedding = model.encode(query)

for doc in documents:
    doc_embedding = model.encode(doc)

    score = cosine_similarity(
        [query_embedding],
        [doc_embedding]
    )[0][0]

    print(f"{score:.3f} -> {doc}")