# 🎓 AI Campus Assistant

An AI-powered university assistant built with **Python, Streamlit, ChromaDB, Sentence Transformers, and Google Gemini API**.

The application uses **Retrieval-Augmented Generation (RAG)** to answer student questions based only on university documents. Instead of relying on general AI knowledge, it retrieves relevant information from the document database before generating a response.

---

# 📌 Features

* AI-powered university assistant
* Retrieval-Augmented Generation (RAG)
* Semantic search using ChromaDB
* Sentence Transformer embeddings
* Google Gemini integration
* Modern Streamlit interface
* Chat history support
* New Chat functionality
* Dark mode UI
* Fast document retrieval

---

## 📸 Application Preview

![AI Campus Assistant](assets/screenshot/ai_campus_assistant.png)

# 🛠 Technologies Used

* Python
* Streamlit
* Google Gemini API
* ChromaDB
* Sentence Transformers
* python-dotenv

---

# 📂 Project Structure

```
AI_Campus_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
│
├── documents/
│
├── chroma_db/
│
├── assets/
│
├── ui/
│
└── src/
    ├── chatbot/
    ├── embeddings/
    ├── ingestion/
    ├── llm/
    └── vector_store/
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/amanfatima2436-create/AI-Campus-Assistant.git
```

Move into the project folder

```bash
cd AI-Campus-Assistant
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 💬 Example Questions

* What are the admission requirements?
* What documents are required?
* Is hostel accommodation available?
* What scholarships are offered?
* What is the fee structure?
* Do I need passport-size photographs?

---

# 🚀 Future Improvements

* Multiple document upload
* PDF support
* Voice input
* User authentication
* Conversation memory
* Source citations
* Mobile responsive interface

---

# 👨‍💻 Developer

**Aman Fatima**

Software Engineering Student

Riphah International University

---

# ⭐ If you found this project useful, consider giving it a star.