# KaStack Hybrid RAG Persona Chatbot

## Overview

This project is a Hybrid RAG (Retrieval-Augmented Generation) system built for the KaStack AI/ML Engineer Internship Assignment.

The system processes conversation datasets chronologically, detects topic changes, creates checkpoint summaries, extracts user persona, and answers questions using both semantic retrieval and persona-aware context.

---

# Features

## Part 1 — Hybrid RAG System

### Chronological Conversation Processing

* Conversations are processed message-by-message in chronological order.
* Each conversation row from the CSV is split into individual messages.

### Topic Checkpoints

* Topic changes are detected using semantic similarity.
* When similarity drops below a threshold, a new topic checkpoint is created.
* Each topic contains:

  * Topic ID
  * Messages
  * Topic Summary

### 100 Message Checkpoints

* Independent summaries are generated for every 100 messages.
* These checkpoints help preserve long conversation memory.

### Hybrid Retrieval

The chatbot uses:

#### Dense Retrieval

* FAISS Vector Database
* HuggingFace Embeddings
* Semantic Search

#### Sparse Retrieval

* BM25 Retriever
* Keyword-based retrieval

Both retrieval methods are combined for improved relevance.

---

# Part 2 — Persona Extraction

The system extracts:

* Habits
* Personal facts
* Personality traits
* Communication style

Persona is generated only from conversation evidence.

---

# Part 3 — Chatbot

The chatbot can answer:

* What kind of person is this user?
* What are their habits?
* How do they communicate?
* What topics do they discuss?

The chatbot combines:

* Persona data
* Topic summaries
* Retrieved conversation chunks

---

# Tech Stack

| Component        | Technology         |
| ---------------- | ------------------ |
| Backend          | FastAPI            |
| LLM              | Gemini 2.5 Flash   |
| Embeddings       | all-MiniLM-L6-v2   |
| Vector DB        | FAISS              |
| Sparse Retrieval | BM25               |
| Frontend         | HTML + TailwindCSS |
| Framework        | LangChain          |

---

# Project Structure

```bash
kastack_assignment_rag/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── data_loader.py
│   ├── chunking.py
│   ├── vector_store.py
│   ├── bm25_retriever.py
│   ├── retriever.py
│   ├── topic.py
│   ├── checkpoint.py
│   ├── summarizer.py
│   ├── persona.py
│   └── rag.py
│
├── data/
│   └── conversations.csv
│
├── index.html
├── requirements.txt
├── .env
└── README.md
```

---

# System Architecture

```text
CSV Conversations
        ↓
Chronological Message Processing
        ↓
Chunking
        ↓
Embeddings Generation
        ↓
FAISS Vector Store
        ↓
Hybrid Retrieval (FAISS + BM25)
        ↓
Topic Checkpoints + Persona
        ↓
Gemini LLM
        ↓
Final Answer
```

---

# How Topic Detection Works

1. Messages are processed chronologically.
2. SentenceTransformer embeddings are generated.
3. Cosine similarity is calculated between consecutive messages.
4. If similarity falls below threshold:

   * A new topic checkpoint is created.
5. Topic summaries are generated.

This allows dynamic topic segmentation instead of treating the entire conversation as one topic.

---

# How Retrieval Works

## Dense Retrieval

* User query is converted into embeddings.
* FAISS retrieves semantically similar chunks.

## Sparse Retrieval

* BM25 retrieves keyword-relevant chunks.

## Hybrid Retrieval

* Results from FAISS and BM25 are combined.
* Duplicate chunks are removed.
* Most relevant chunks are sent to the LLM.

---

# How Persona Is Built

The system analyzes conversation patterns to extract:

* Habits
* Personality traits
* Communication style
* Personal facts

Examples:

* Friendly tone
* Short responses
* Emotional communication
* Frequent discussion topics

Persona extraction is based only on observable conversation signals.

---

# Installation

## 1. Clone Repository

```bash
git clone <your-github-repo>
cd kastack_assignment_rag
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Requirements

```bash
pip install -r requirements.txt
```

---

# Required Packages

```txt
fastapi
uvicorn
pandas
numpy
python-dotenv
langchain
langchain-community
langchain-text-splitters
langchain-google-genai
langchain-huggingface
faiss-cpu
sentence-transformers
rank-bm25
```

---

# Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

---

# Running the Backend

```bash
uvicorn app.main:app --reload
```

Expected Output:

```text
🚀 Starting system...
✅ Total messages loaded
✅ Created chunks
✅ Vector DB ready
👉 Building checkpoints...
👉 Extracting persona...
🎯 System ready!
```

---

# Running the Frontend

Open:

```text
index.html
```

in browser.

Backend should already run on:

```text
http://127.0.0.1:8000
```

---

# API Endpoints

## Swagger Docs

```text
http://127.0.0.1:8000/docs
```

---

## Ask Questions

```http
GET /ask?q=What are their habits?
```

---

## Persona Endpoint

```http
GET /persona
```

---

# Example Questions

* What kind of person is this user?
* What are their habits?
* How do they communicate?
* What topics do they usually discuss?
* What personality traits can be observed?

---

# Optimization Techniques Used

To improve scalability and performance:

* Limited heavy summarization operations
* Controlled chunk size
* Reduced overlap in chunking
* Limited token output from LLM
* Combined sparse and dense retrieval
* Used lightweight embedding model

---

# Assignment Requirements Coverage

| Requirement              | Status |
| ------------------------ | ------ |
| Chronological processing | ✅      |
| Topic checkpoints        | ✅      |
| 100-message checkpoints  | ✅      |
| Hybrid RAG               | ✅      |
| Persona extraction       | ✅      |
| Chatbot                  | ✅      |
| Relevant retrieval       | ✅      |
| FastAPI backend          | ✅      |
| Frontend UI              | ✅      |

---

# Future Improvements

* Better topic segmentation using clustering
* Streaming responses
* Database persistence
* Reranking models
* Advanced persona memory
* Multi-user support

---

# Demo

## Suggested Demo Flow

1. Start backend
2. Open frontend
3. Ask personality questions
4. Ask topic-related questions
5. Show persona extraction
6. Explain hybrid retrieval

---

# Author

Yash Saini

AI/ML + GenAI Developer
