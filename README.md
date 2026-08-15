<div align="center">
# ✦ Student AI Assistant
 
### A Retrieval-Augmented Generation (RAG) Chatbot for Course Materials
 
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-VectorDB-FF6F61?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Gemini-Flash-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
 
![Status](https://img.shields.io/badge/status-active-6fcf97?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Maintained](https://img.shields.io/badge/maintained-yes-brightgreen?style=flat-square)
 
*Ask a question. Get an answer grounded entirely in your own lecture notes, PDFs, and study guides — with sources cited, every time.*
 
</div>
<br>
<div align="center">
  <img src="readme_assets/chatbot-ui.png" alt="Student AI Assistant chat interface" width="850">
  <p><em>Conversational memory, source citation chips, and grounded answers — live in the browser.</em></p>
</div>
<br>
---
 
## 👋 About This Project
 
**Student AI Assistant** is a full-stack Retrieval-Augmented Generation chatbot built as part of the **Alphatron Technologies AI Engineering Internship — Task 3 (Intermediate Level)**.
 
Instead of hallucinating answers from general training data, this chatbot only answers using content actually retrieved from your own uploaded course materials — lecture PDFs, DOCX study guides, TXT notes, and XLSX topic sheets. If the answer isn't in the documents, it says so honestly instead of making something up.
 
<table>
<tr>
<td width="50%" valign="top">
### 🎯 What it does
- Ingests PDF / DOCX / TXT / XLSX course material
- Splits and embeds content into a vector database
- Retrieves the most relevant chunks per question
- Generates grounded, cited answers via Gemini
- Remembers conversation context per session
- Cites the exact source file for every answer
</td>
<td width="50%" valign="top">
### 🛠 Built with
- **Backend:** Django + Django REST Framework
- **RAG Orchestration:** LangChain
- **Vector Store:** ChromaDB
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2`
- **LLM:** Google Gemini (`gemini-3.6-flash`)
- **Frontend:** React + Vite
</td>
</tr>
</table>
---
 
## ✨ Features
 
| | Feature | Details |
|---|---|---|
| 📄 | **Multi-format ingestion** | PDF, DOCX, TXT, and XLSX documents are all supported out of the box |
| 🧠 | **Semantic retrieval** | ChromaDB + local embeddings find the most relevant chunks for every query |
| 💬 | **Conversational memory** | Each chat session keeps its own memory, so follow-up questions understand context |
| 📌 | **Source citations** | Every answer shows exactly which file it came from — no black-box answers |
| 🚫 | **Honest refusals** | If the answer isn't in your documents, the bot says so instead of guessing |
| ⚡ | **Resilient ingestion** | Corrupted/oversized PDFs are handled gracefully with per-file timeout protection |
| 🎨 | **Polished UI** | Smooth message animations, live typing indicator, responsive design |
 
---
 
## 🖥️ Preview
 
<div align="center">
  <img src="readme_assets/chatbot-ui.png" alt="Chat UI showing a grounded answer with cited sources" width="800">
</div>
<div align="center">
`"What is a data structure?"` → answered from **`Study_Guide.docx`** + **`lecture2_DataStructure.pdf`**, sources shown inline.
 
</div>
---
 
## 🏗️ How It Works
 
```
┌──────────────────────────────────────────────────────────────────────┐
│                          INGESTION PIPELINE                          │
│                        (run once, or on new docs)                    │
│                                                                        │
│   data/pdf, docx, txt, xlsx                                          │
│          │                                                            │
│          ▼                                                            │
│   DocumentLoader  ──►  TextSplitter  ──►  EmbeddingModel  ──►  Chroma │
│   (loads files)       (chunks text)      (all-MiniLM-L6-v2)   (store)│
└──────────────────────────────────────────────────────────────────────┘
 
┌──────────────────────────────────────────────────────────────────────┐
│                            QUERY PIPELINE                            │
│                         (runs on every message)                      │
│                                                                        │
│   User question                                                       │
│          │                                                            │
│          ▼                                                            │
│   Retriever  ──►  Prompt Builder  ──►  Gemini LLM  ──►  Answer        │
│   (top-k chunks)  (grounded prompt)   (generation)     + sources      │
│          ▲                                                            │
│          │                                                            │
│   Session Memory (per session_id, persists across turns)             │
└──────────────────────────────────────────────────────────────────────┘
```
 
**Two independent flows, sharing the same building blocks:**
 
1. **Ingestion** — a one-time (or re-run-on-update) step that reads your documents, splits them into overlapping chunks, embeds them locally, and stores them in a persistent ChromaDB collection.
2. **Query** — runs on every chat message: retrieves the most relevant chunks for the question, builds a grounded prompt, and asks Gemini to answer *using only that retrieved context* — never its own general knowledge.
---
 
## 📁 Project Structure
 
```
Internship_Task2_Advance/
│
├── backend/
│   ├── rag/
│   │   ├── document_loader.py   # Loads PDF / DOCX / TXT / XLSX
│   │   ├── text_splitter.py     # Chunks documents for embedding
│   │   ├── embeddings.py        # Local HuggingFace embedding model
│   │   ├── vectorstore.py       # ChromaDB wrapper (store + retrieve)
│   │   ├── retriever.py         # Formats retrieved context
│   │   ├── prompts.py           # Grounded system prompt template
│   │   ├── llm.py               # Gemini wrapper
│   │   ├── pipeline.py          # End-to-end RAG pipeline + memory
│   │   └── ingest.py            # Orchestrates the ingestion flow
│   │
│   ├── chatbot/
│   │   ├── views.py             # /api/chat/ and /api/clear/ endpoints
│   │   ├── serializers.py       # Request validation
│   │   └── rag_manager.py       # Per-session pipeline caching
│   │
│   ├── config/                  # Django project settings
│   ├── manage.py
│   ├── requirements.txt
│   └── .env                     # GOOGLE_API_KEY (never committed)
│
├── data/
│   ├── pdf/                     # Lecture slides
│   ├── docx/                    # Study guides
│   ├── txt/                     # Notes
│   └── xlsx/                    # Topic sheets
│
└── frontend/
    ├── src/
    │   ├── App.jsx               # Chat UI logic
    │   └── index.css             # Styling
    ├── package.json
    └── vite.config.js
```
 
---
 
## 🚀 Getting Started
 
### Prerequisites
 
- Python 3.11+
- Node.js 18+
- A Google Gemini API key ([Google AI Studio](https://aistudio.google.com/))
### 1️⃣ Clone the repository
 
```bash
git clone https://github.com/<your-username>/Internship_Task2_Advance.git
cd Internship_Task2_Advance
```
 
### 2️⃣ Backend setup
 
```bash
cd backend
python -m venv .venv
 
# Windows
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
 
pip install -r requirements.txt
```
 
Create a `.env` file inside `backend/`:
 
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```
 
### 3️⃣ Add your course materials
 
Drop your files into the matching `data/` subfolder:
 
```
data/pdf/    → .pdf lecture slides
data/docx/   → .docx study guides
data/txt/    → .txt notes
data/xlsx/   → .xlsx topic sheets
```
 
### 4️⃣ Run ingestion (builds the vector database)
 
```bash
python -m rag.ingest
```
 
You'll see live progress as each document is loaded, split into chunks, and embedded:
 
```
Embedded 100/10870 chunks...
Embedded 200/10870 chunks...
...
INGESTION COMPLETE
```
 
### 5️⃣ Apply migrations & start the backend
 
```bash
python manage.py migrate
python manage.py runserver
```
 
Backend now running at `http://127.0.0.1:8000/`
 
### 6️⃣ Start the frontend
 
```bash
cd ../frontend
npm install
npm run dev
```
 
Frontend now running at `http://localhost:5173/` 🎉
 
---
 
## 💬 Usage
 
1. Open the app in your browser.
2. Ask a question about your course materials — e.g. *"What is hashing?"*
3. Get an answer grounded in your actual documents, with the source file shown below the reply.
4. Ask a follow-up question — the bot remembers the conversation within that session.
5. Click **New chat** to start a fresh session with cleared memory.
**Try these:**
- "What is a data structure?"
- "What's the time complexity of merge sort?"
- "Explain database normalization"
- "What is a collision in hashing?"
---
 
## 🧩 Design Decisions
 
- **Local embeddings over API embeddings** — `all-MiniLM-L6-v2` runs on CPU with no external API cost or rate limits, keeping ingestion self-contained.
- **Session-scoped memory** — each `session_id` gets its own cached `RAGPipeline` instance server-side, so conversation history persists correctly across requests without a database.
- **Strict grounding prompt** — the system prompt explicitly forbids the model from using general knowledge, so answers are always traceable back to a real document.
- **Resilient PDF parsing** — corrupted or malformed PDFs (bad internal page-label structures) are handled via `PyMuPDF` with a background-thread timeout, so one broken file can never hang the entire ingestion pipeline.
---
 
## 🔮 Future Improvements
 
- Add a similarity-score threshold so genuinely out-of-scope questions never retrieve loosely related chunks
- Persist chat history to a database instead of in-memory dict (survives server restarts)
- Add a re-ranking step after initial retrieval for higher answer precision
- Support incremental ingestion (only embed newly added files, not the whole corpus)
- Deploy with a production-grade ASGI server instead of the Django dev server
---
 
<div align="center">
### 👤 Author
 
**Muzammil Ahmed**
Computer Science Undergraduate · NED University of Engineering & Technology
AI Engineering Intern — Alphatron Technologies · Task 3 (Intermediate Level)
 
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/muzammilahmed321)
 
<br>
*Built with curiosity, a lot of debugging, and one very stubborn corrupted PDF.* ✦
 
</div>
 
