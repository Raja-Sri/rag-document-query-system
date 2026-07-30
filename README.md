# RAG Document Query System
A Context-Aware Retrieval-Augmented Generation (RAG) application that allows users to upload documents and ask natural language questions. The system retrieves the most relevant document chunks using vector embeddings and generates accurate answers using a Large Language Model (LLM).

## Features
- Upload PDF, DOCX, and TXT documents
- Automatic document preprocessing and chunking
- Vector indexing using ChromaDB
- Semantic retrieval with Hugging Face embeddings
- Context-aware answer generation using Groq LLM
- Flask-based web interface
- Query history management


## Tech Stack
### Backend
- Python
- Flask
### AI & NLP
- LangChain
- Hugging Face Sentence Transformers
- ChromaDB
- Groq API
### Document Processing
- PyPDF
- python-docx
### Frontend
- HTML
- CSS
- JavaScript


## Project Structure
```
RAG_Project/
│
├── Src/                 # Core RAG pipeline
├── ui/                  # Flask web application
├── Data/
│   ├── Documents/       # Uploaded documents
│   └── Queries/         # Query history
├── requirements.txt
├── sanity_check.py
└── README.md
```

## How It Works
1. Upload one or more documents.
2. Documents are split into meaningful chunks.
3. Embeddings are generated using Hugging Face Sentence Transformers.
4. ChromaDB stores the vector embeddings.
5. User asks a question.
6. Relevant chunks are retrieved using semantic similarity.
7. Groq LLM generates an answer using only the retrieved context.


## Installation

Clone the repository

```bash
git clone https://github.com/Raja-Sri/rag-document-query-system.git
cd rag-document-query-system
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

Create a `.env` file

```
GROQ_API_KEY=your_api_key_here
```

Run the application

```bash
python ui/app.py
```

Open

```
http://127.0.0.1:5000
```

## Future Improvements

- Multiple LLM support
- Multiple document support
- User authentication
- Conversation history
- Streaming responses
- Cloud deployment
- OCR support for scanned PDFs


## Author

**Raja Sri Yayavaram**

B.Tech CSE (Data Science)
