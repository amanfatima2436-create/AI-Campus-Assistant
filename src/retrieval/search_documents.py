import chromadb
from sentence_transformers import SentenceTransformer
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    local_files_only=True
)
client = chromadb.PersistentClient(
    path="database/chroma_db"
)

collection = client.get_or_create_collection(
    name="university_documents"
)

query = input("Ask a question: ")
query_embedding = model.encode(query)
results = collection.query(
    query_embeddings=[
        query_embedding.tolist()
    ],
    n_results=2
)
for i, document in enumerate(results["documents"][0], start=1):
    print(f"\nResult {i}")
    print("-" * 40)
    print(document)
