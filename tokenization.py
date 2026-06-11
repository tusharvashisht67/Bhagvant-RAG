from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

text = "Krishna teaches us to perform our duty."

tokens = tokenizer.tokenize(text)
print("Tokens:", tokens)

token_ids = tokenizer.encode(text)

print("Token IDs:", token_ids)