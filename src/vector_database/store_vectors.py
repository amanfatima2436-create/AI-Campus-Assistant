import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path
from src.chunking.split_documents import split_into_chunks

client = chromadb.PersistentClient(
    path="database/chroma_db"
)
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    local_files_only=True
)

collection = client.get_or_create_collection(
    name="university_documents"
)

print(collection.name)
file_path = Path("documents/sample_documents/admission_guide.txt")

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

chunks = split_into_chunks(content)

ids = []
embeddings = []
metadatas = []
for i, chunk in enumerate(chunks, start=1):
    ids.append(f"chunk_{i}")
    embedding = model.encode(chunk)
    embeddings.append(embedding.tolist())
    metadatas.append(
    {
        "source": "admission_guide.txt"
    }
)
    
collection.add(
    ids=ids,
    documents=chunks,
    embeddings=embeddings,
    metadatas=metadatas
)

print(collection.count())



