from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
sentence = "What documents are required for admission?"
embedding = model.encode(sentence)
print(embedding)
print(len(embedding))
