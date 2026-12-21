# AI Campus Assistant

An AI-powered university information assistant built with **Python, Streamlit, ChromaDB, Sentence Transformers, and Google Gemini API**.

The application implements **Retrieval-Augmented Generation (RAG)** to answer student questions using information retrieved from university documents. Instead of relying entirely on the language model's general knowledge, it retrieves relevant document chunks from a local vector database and provides them as context to Google Gemini.

## Features

- **Retrieval-Augmented Generation (RAG):** Grounds responses in retrieved university documents.
- **Semantic Search:** Retrieves relevant document chunks using vector similarity.
- **Text Embeddings:** Uses Sentence Transformers (`all-MiniLM-L6-v2`) to generate embeddings.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Google Gemini Integration:** Generates natural-language answers using retrieved context.
- **Interactive Streamlit Interface:** Provides a user-friendly chat experience.
- **Chat History:** Maintains conversation messages during the active Streamlit session.
- **New Chat Functionality:** Allows users to start a new conversation.
- **Custom UI:** Includes a dark-themed interface.

## Application Preview

![AI Campus Assistant](assets/screenshot/ai_campus_assistant.png)

## RAG Architecture

The application follows this workflow:

```text
University Documents
        |
        v
Document Loading
        |
        v
Text Chunking
        |
        v
Sentence Transformer
        |
        v
Vector Embeddings
        |
        v
ChromaDB
        |
        v
User Question
        |
        v
Query Embedding
        |
        v
Semantic Retrieval
        |
        v
Retrieved Context
        |
        v
Google Gemini API
        |
        v
Generated Answer
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| ChromaDB | Vector storage and semantic retrieval |
| Sentence Transformers | Text embedding generation |
| Google Gemini API | Context-based answer generation |
| python-dotenv | Environment variable management |

## Project Structure

```text
AI-Campus-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   └── screenshot/
│
├── documents/
│   └── sample_documents/
│       └── admission_guide.txt
│
├── src/
│   ├── chatbot/
│   │   └── chatbot.py
│   │
│   ├── chunking/
│   │   └── split_documents.py
│   │
│   ├── document_loader/
│   ├── embeddings/
│   ├── llm/
│   ├── preprocessing/
│   ├── retrieval/
│   ├── utils/
│   │
│   └── vector_database/
│       └── store_vectors.py
│
├── ui/
│
└── database/
    └── chroma_db/
```

*Note: The ChromaDB database is generated locally during document ingestion and is not included in the repository.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amanfatima2436-create/AI-Campus-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Campus-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your Google Gemini API key.

Keep your API key private. Do not upload your `.env` file to GitHub.

## Prepare the Vector Database

Before running the application, populate the ChromaDB collection by executing the document-ingestion script:

```bash
python -m src.vector_database.store_vectors
```

This script:

1. Loads the sample admission guide.
2. Splits its content into smaller chunks.
3. Generates embeddings using Sentence Transformers.
4. Stores the document chunks and embeddings in ChromaDB.

**Embedding model requirement:** The current implementation uses `local_files_only=True`, so the `all-MiniLM-L6-v2` model must already be available in the local Sentence Transformers cache.

## Run the Application

After preparing the vector database, start the Streamlit application:

```bash
streamlit run app.py
```

Streamlit will provide a local URL where the assistant can be accessed through a web browser.

## Example Questions

- What are the admission requirements?
- What documents are required for admission?
- Is hostel accommodation available?
- What scholarships are offered?
- What is the fee structure?
- Do I need passport-size photographs?

The assistant attempts to answer using the information retrieved from the university document collection.

## Current Limitations

- The current ingestion pipeline processes a sample admission guide.
- Retrieval currently returns the two most relevant document chunks.
- The embedding model must be available locally before execution.
- Source citations and document references are not currently implemented.
- Chat history is maintained within the active Streamlit session rather than stored permanently.

## Future Improvements

- Support for multiple university documents.
- PDF document ingestion.
- Improved retrieval and relevance filtering.
- Source citations and document references.
- Persistent conversation history.
- Voice-based interaction.
- User authentication.
- Responsive interface improvements.

## Developer

**Aman Fatima**  
Software Engineering Student  
Riphah International University

---

If you find this project useful, consider giving the repository a ⭐.
