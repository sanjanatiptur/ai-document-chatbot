# AI Document Chatbot (RAG)

A full-stack AI application that answers questions using Retrieval-Augmented Generation (RAG).

The system retrieves relevant information from documents and generates accurate responses using a local LLM.

---

## Tech Stack

* React (TypeScript)
* FastAPI (Python)
* Ollama (Llama3)
* Chroma (vector database)

---

## How It Works

User Question
↓
Backend API (`/chat`)
↓
Embedding generation
↓
Vector search (Chroma)
↓
Retrieve relevant documents
↓
Send context to LLM
↓
Generate answer

---

## Features

* Chat-based UI
* Conversation history
* Loading state ("Thinking...")
* Local LLM (no API cost)
* Reduced hallucination using context

---

## Screenshots

![Chat UI](frontend/public/screenshots/chat.png)

---

## Run the Project

### Backend

cd backend
venv\Scripts\activate
uvicorn main:app --reload

### Frontend

cd frontend
npm start

---

## Example Questions

* What is RAG?
* How does RAG work?

---

## Future Improvements

* File upload support
* Source display
* Chat memory

---

## Author

Sanjana TS
