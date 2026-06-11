from transformers import AutoTokenizer, AutoModel
import torch

# Model aur tokenizer load karo
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModel.from_pretrained("bert-base-uncased")

text = " Wikipedia is a free online encyclopedia written and maintained by a community."

# Text -> Token IDs
inputs = tokenizer(text, return_tensors="pt")

# Embeddings generate karo
with torch.no_grad():
    outputs = model(**inputs)

# Last hidden state
embeddings = outputs.last_hidden_state

print("Embedding Shape:")
print(embeddings.shape)

print("\nFirst Token Embedding:")
print(embeddings[0][0])