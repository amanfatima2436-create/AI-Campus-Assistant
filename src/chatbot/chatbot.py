import os

import chromadb
from dotenv import load_dotenv
from google import genai
from sentence_transformers import SentenceTransformer

# -----------------------------
# Load Environment Variables
# -----------------------------

load_dotenv()

print("chatbot.py has been loaded")
print("API Key Loaded:", os.getenv("GEMINI_API_KEY") is not None)

# -----------------------------
# Load Embedding Model
# -----------------------------

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    local_files_only=True
)

# -----------------------------
# Gemini Client
# -----------------------------

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# -----------------------------
# ChromaDB
# -----------------------------

chroma_client = chromadb.PersistentClient(
    path="database/chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="university_documents"
)

# -----------------------------
# Retrieve Context
# -----------------------------

def retrieve_context(query):

    query_embedding = embedding_model.encode(query)

    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=2
    )

    context = "\n\n".join(results["documents"][0])

    return context


# -----------------------------
# Generate Answer
# -----------------------------

def generate_answer(query, context):

    prompt = f"""
You are an AI Campus Assistant.

Answer the user's question using ONLY the context provided below.

If the answer is not found in the context, reply exactly:

"I couldn't find that information in the university documents."

Context:
{context}

Question:
{query}
"""

    response = gemini_client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents=prompt
    )

    return response.text


# -----------------------------
# Chatbot Function
# -----------------------------

def ask_chatbot(query):

    print("ask_chatbot() called")

    context = retrieve_context(query)

    print("\n========== CONTEXT ==========\n")
    print(context)
    print("\n=============================\n")

    answer = generate_answer(query, context)

    return answer


# -----------------------------
# Testing
# -----------------------------

if __name__ == "__main__":

    query = input("Ask a question: ")

    answer = ask_chatbot(query)

    print("\n========== ANSWER ==========\n")
    print(answer)
    print("\n============================")