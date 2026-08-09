
# 📚 LangChain RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built using **LangChain**, **ChromaDB**, and **HuggingFace Embeddings**. The chatbot retrieves relevant information from local documents and generates context-aware responses using a Large Language Model (LLM).

---

## 🚀 Features

- 📄 Load documents from local files
- ✂️ Split documents into manageable chunks
- 🔍 Generate semantic embeddings using HuggingFace
- 🗂️ Store embeddings in Chroma Vector Database
- 📌 Retrieve the most relevant document chunks
- 🤖 Generate answers using an LLM
- ⚡ Simple command-line interface

---

## 🛠️ Tech Stack

- Python
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Sentence Transformers
- OpenAI / Groq (Configurable)
- Python Dotenv

---

## 📂 Project Structure

```text
langchain-rag-chatbot/
│
├── data/                  # Source documents
├── chroma/                # Chroma vector database
├── create_database.py     # Creates vector database
├── query_data.py          # Ask questions
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/langchain-rag-chatbot.git

cd langchain-rag-chatbot
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory.

Example:

```env
OPENAI_API_KEY=your_api_key
```

or

```env
GROQ_API_KEY=your_api_key
```

---

## 📄 Add Your Documents

Place your documents inside the `data/` folder.

Example:

```text
data/
    alice_in_wonderland.md
```

You can also add:

- TXT
- Markdown
- PDF (with the appropriate loader)

---

## 🧠 Create Vector Database

Run

```bash
python create_database.py
```

This will:

- Load documents
- Split them into chunks
- Generate embeddings
- Store them inside ChromaDB

---

## 💬 Ask Questions

Run

```bash
python query_data.py
```

Example

```text
Question:
Who is Alice?

Answer:
Alice is the main character of Alice's Adventures in Wonderland...
```

---

## 🔄 How It Works

```text
Documents
      │
      ▼
Document Loader
      │
      ▼
Text Splitter
      │
      ▼
HuggingFace Embeddings
      │
      ▼
Chroma Vector Database
      │
      ▼
Similarity Search
      │
      ▼
Retrieved Context
      │
      ▼
Large Language Model
      │
      ▼
Final Answer
```

---

## 📚 Concepts Used

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- Vector Databases
- Document Chunking
- Similarity Search
- Prompt Engineering
- Large Language Models

---

## 🎯 Future Improvements

- Upload PDF documents through a UI
- Streamlit/Gradio frontend
- Conversation memory
- Support multiple document formats
- Source citation
- Hybrid search
- Web interface using FastAPI
- Deploy on Render or Hugging Face Spaces

---

## 📸 Sample Workflow

```text
User Question
      │
      ▼
Retrieve Relevant Chunks
      │
      ▼
Generate Context
      │
      ▼
LLM
      │
      ▼
Final Answer
```

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Abdul Haadi**

AI & Data Science Student

Passionate about AI, Machine Learning, Backend Development, and Building Intelligent Applications.
