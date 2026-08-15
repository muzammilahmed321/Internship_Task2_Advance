<div align="center">

# ✦ Student AI Assistant

### A Retrieval-Augmented Generation (RAG) Chatbot for University Course Materials

<p>
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge" alt="LangChain">
  <img src="https://img.shields.io/badge/ChromaDB-VectorDB-FF6F61?style=for-the-badge" alt="ChromaDB">
  <img src="https://img.shields.io/badge/Gemini-LLM-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini">
</p>

<p>
  <img src="https://img.shields.io/badge/Status-Active-2ea44f?style=flat-square">
  <img src="https://img.shields.io/badge/Level-Intermediate-blue?style=flat-square">
  <img src="https://img.shields.io/badge/RAG-Grounded%20QA-purple?style=flat-square">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square">
</p>

<br>

<a href="https://readme-typing-svg.demolab.com/">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&pause=1000&color=6C63FF&center=true&vCenter=true&width=700&lines=Ask+your+course+material.;Get+grounded+AI+answers.;Retrieve+relevant+documents.;Learn+smarter+with+RAG." alt="Typing Animation">
</a>

<br><br>

**Ask a question → Retrieve relevant content → Generate a grounded answer → See the source**

</div>

---

# 📚 About the Project

**Student AI Assistant** is a full-stack **Retrieval-Augmented Generation (RAG)** chatbot designed to help university students interact with their course materials using natural language.

The system allows students to ask questions about their own study material instead of manually searching through multiple lecture files.

The chatbot supports:

* PDF lecture notes
* DOCX study guides
* TXT notes
* XLSX course/topic sheets

The documents are loaded, divided into smaller chunks, converted into embeddings, and stored in **ChromaDB**. When a student asks a question, the system retrieves the most relevant information and sends it to the **Gemini LLM** with a strict prompt.

The goal is to generate answers based on the provided academic material rather than relying only on the model's general knowledge.

---

# 🎯 Project Objectives

The main objectives of this project are:

* Build a practical RAG-based AI chatbot.
* Allow students to ask questions from their course materials.
* Support multiple document formats.
* Convert documents into searchable vector embeddings.
* Store and retrieve information using ChromaDB.
* Use LangChain to manage the RAG workflow.
* Use Gemini for natural-language answer generation.
* Maintain conversation context during a chat session.
* Provide source information with generated answers.
* Reduce hallucination by grounding answers in retrieved documents.
* Create a simple and responsive web interface.

---

# 🏫 Real-World Problem

Students often have course information spread across many:

* Lecture PDFs
* Notes
* Study guides
* Excel sheets
* Documents
* Other learning materials

Finding a specific concept can take a lot of time.

For example, a student may ask:

> **"What is hashing and what is its time complexity?"**

Instead of opening several PDFs and searching manually, the student can simply ask the chatbot.

The system searches the uploaded academic material and generates an answer using the most relevant content.

---

# 💡 Proposed Solution

The project uses **Retrieval-Augmented Generation (RAG)**.

Instead of asking the LLM to answer directly, the system follows these steps:

1. Load the student's documents.
2. Extract their text.
3. Split the text into smaller chunks.
4. Convert chunks into vector embeddings.
5. Store embeddings in ChromaDB.
6. Receive a student's question.
7. Search for the most relevant chunks.
8. Build a grounded prompt.
9. Send the prompt and retrieved context to Gemini.
10. Generate the final answer.
11. Return the answer together with source information.

This makes the chatbot more useful for academic question answering because the response is connected to the student's actual study material.

---

# ✨ Key Features

| Feature                   | Description                                                              |
| ------------------------- | ------------------------------------------------------------------------ |
| 📄 Multi-format Documents | Supports PDF, DOCX, TXT and XLSX                                         |
| 🧩 Document Chunking      | Splits large documents into smaller searchable sections                  |
| 🔢 Local Embeddings       | Uses `all-MiniLM-L6-v2` for document embeddings                          |
| 🗄️ Vector Database       | Stores embeddings using ChromaDB                                         |
| 🔎 Semantic Retrieval     | Finds relevant content based on meaning                                  |
| 🤖 Gemini LLM             | Generates natural-language answers                                       |
| 🧠 Conversational Memory  | Maintains context within a session                                       |
| 📌 Source Citations       | Shows the source document used for an answer                             |
| 🚫 Grounded Answers       | Prevents the model from freely guessing outside the context              |
| ⚡ Resilient Ingestion     | Handles document-processing problems without stopping the entire process |
| 🎨 Modern UI              | React-based responsive chatbot interface                                 |

---

# 🖥️ User Interface

The project includes a React-based chatbot interface designed for simple student interaction.

<div align="center">

<img src="docs/chatbot-ui.png" alt="Student AI Assistant UI" width="850">

<br>

<em>Student AI Assistant — Chat interface with grounded answers and source information.</em>

</div>

### UI includes

* Chat-based interaction
* User and AI messages
* Loading/typing feedback
* New chat functionality
* Source information
* Responsive layout
* Smooth message interactions

---

# 🏗️ System Architecture

The project contains two main pipelines:

### 1. Document Ingestion Pipeline

```text
                    COURSE MATERIALS
                          │
          ┌───────────────┼────────────────┐
          │               │                │
         PDF             DOCX             TXT/XLSX
          │               │                │
          └───────────────┼────────────────┘
                          ▼
                 DocumentLoader
                          │
                          ▼
                  Text Splitter
                          │
                          ▼
                 Embedding Model
                 all-MiniLM-L6-v2
                          │
                          ▼
                     ChromaDB
                   Vector Storage
```

### 2. Question Answering Pipeline

```text
                    Student Question
                           │
                           ▼
                      Retriever
                           │
                           ▼
                  Relevant Chunks
                           │
                           ▼
                    Prompt Builder
                           │
                           ▼
                      Gemini LLM
                           │
                           ▼
                   Generated Answer
                           │
                           ▼
                  Answer + Sources
```

---

# 🔄 Complete RAG Workflow

```text
┌──────────────────────────────────────────────────────────┐
│                    DOCUMENT INGESTION                    │
└──────────────────────────────────────────────────────────┘

 PDF / DOCX / TXT / XLSX
           │
           ▼
   Document Loader
           │
           ▼
    Text Extraction
           │
           ▼
     Text Splitter
           │
           ▼
      Text Chunks
           │
           ▼
   Embedding Model
           │
           ▼
    Vector Embeddings
           │
           ▼
       ChromaDB
           │
           ▼
      Vector Index


┌──────────────────────────────────────────────────────────┐
│                    QUERY PROCESSING                       │
└──────────────────────────────────────────────────────────┘

       Student Question
              │
              ▼
         Query Embedding
              │
              ▼
        Similarity Search
              │
              ▼
       Relevant Documents
              │
              ▼
        Context Builder
              │
              ▼
       Grounded Prompt
              │
              ▼
          Gemini LLM
              │
              ▼
       Final AI Answer
              │
              ▼
       Source Information
```

---

# 🔁 Conversation State

The chatbot maintains conversation context using a session-based approach.

```text
              ┌───────────────┐
              │   New Chat    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Create Session│
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ User Question │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Retrieve Data │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Generate Answer│
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Store Context │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │Follow-up Query│
              └───────────────┘
```

Clicking **New Chat** creates a fresh conversation session.

---

# 🧠 RAG Methodology

The system follows the standard RAG architecture.

### Step 1 — Document Loading

The `DocumentLoader` reads documents from:

```text
data/
├── pdf/
├── docx/
├── txt/
└── xlsx/
```

Supported formats:

```text
PDF
DOCX
TXT
XLSX
```

---

### Step 2 — Text Splitting

Large documents are divided into smaller chunks using:

```text
RecursiveCharacterTextSplitter
```

The purpose is to create manageable pieces of information that can be retrieved efficiently.

---

### Step 3 — Embedding Generation

Each text chunk is converted into a numerical vector using:

```text
sentence-transformers/all-MiniLM-L6-v2
```

These vectors represent the semantic meaning of the text.

---

### Step 4 — Vector Storage

The embeddings are stored in:

```text
ChromaDB
```

This allows the system to perform similarity searches when a student asks a question.

---

### Step 5 — Retrieval

When a question is received, the retriever searches ChromaDB and returns the most relevant chunks.

The system uses configurable **Top-K retrieval** to control how many relevant chunks are passed to the LLM.

---

### Step 6 — Prompt Engineering

The retrieved information is placed inside a controlled prompt.

The model is instructed to:

* Use the provided context.
* Avoid unsupported information.
* Give clear answers.
* Admit when the required information is not available.
* Provide source information when relevant.

---

### Step 7 — Answer Generation

The retrieved context and user question are passed to Gemini.

Gemini then generates a student-friendly answer using the retrieved academic content.

---

### Step 8 — Conversational Memory

Each chat session maintains its own conversation context.

This allows follow-up questions such as:

```text
Student:
What is hashing?

AI:
Hashing is...

Student:
What is its time complexity?

AI:
For the hashing operation...
```

The second question can use the previous conversation context.

---

# 🛠️ Technology Stack

| Category             | Technology                 |
| -------------------- | -------------------------- |
| Programming Language | Python 3.11                |
| Backend              | Django 5.2                 |
| API                  | Django REST Framework      |
| RAG Framework        | LangChain                  |
| LLM                  | Google Gemini              |
| Vector Database      | ChromaDB                   |
| Embeddings           | Sentence Transformers      |
| Embedding Model      | all-MiniLM-L6-v2           |
| Frontend             | React 18                   |
| Build Tool           | Vite                       |
| Database             | SQLite                     |
| Environment          | Python Virtual Environment |
| Version Control      | Git + GitHub               |

---

# 📁 Project Structure

```text
Internship_Task2_Advance/
│
├── backend/
│   │
│   ├── chatbot/
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── rag_manager.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── embeddings.py
│   │   ├── ingest.py
│   │   ├── llm.py
│   │   ├── pipeline.py
│   │   ├── prompts.py
│   │   ├── retriever.py
│   │   ├── text_splitter.py
│   │   └── vectorstore.py
│   │
│   ├── chroma_db/
│   ├── config/
│   ├── .env
│   ├── db.sqlite3
│   ├── manage.py
│   └── requirements.txt
│
├── data/
│   ├── docx/
│   │   └── Study_Guide.docx
│   │
│   ├── pdf/
│   │   ├── lecture1_Sorting.pdf
│   │   ├── lecture2_DataStructure.pdf
│   │   ├── lecture4_Hashing.pdf
│   │   ├── lecture5_Python_Tutorial.pdf
│   │   └── lecture6_Data_Base_Management.pdf
│   │
│   ├── txt/
│   │   └── Important_Topics.txt
│   │
│   └── xlsx/
│       └── Course_Topics.xlsx
│
├── docs/
│   └── chatbot-ui.png
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── .gitignore
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── README.md
│   └── vite.config.js
│
├── tests/
├── .gitattributes
├── .gitignore
└── README.md
```

---

# 🚀 Installation and Setup

## Prerequisites

Make sure the following are installed:

* Python 3.11+
* Node.js 18+
* npm
* Git
* Google Gemini API key

---

# 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/Internship_Task2_Advance.git

cd Internship_Task2_Advance
```

---

# 2. Backend Setup

Open a terminal and move into the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 3. Configure Environment Variables

Create:

```text
backend/.env
```

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

> **Important:** Never commit your `.env` file or API key to GitHub.

---

# 4. Add Course Materials

Place your documents inside the appropriate folders:

```text
data/pdf/
data/docx/
data/txt/
data/xlsx/
```

Example:

```text
data/
├── pdf/
│   ├── lecture1_Sorting.pdf
│   ├── lecture2_DataStructure.pdf
│   └── lecture4_Hashing.pdf
│
├── docx/
│   └── Study_Guide.docx
│
├── txt/
│   └── Important_Topics.txt
│
└── xlsx/
    └── Course_Topics.xlsx
```

---

# 5. Run Document Ingestion

From the `backend` directory:

```bash
python -m rag.ingest
```

The ingestion process will:

```text
Load Documents
      ↓
Extract Text
      ↓
Split Text
      ↓
Generate Embeddings
      ↓
Store in ChromaDB
```

Example progress:

```text
Loading documents...
Processing PDF...
Processing DOCX...
Processing TXT...
Processing XLSX...

Creating chunks...
Generating embeddings...

INGESTION COMPLETE
```

---

# 6. Apply Django Migrations

```bash
python manage.py migrate
```

---

# 7. Start the Backend

```bash
python manage.py runserver
```

The backend will normally run at:

```text
http://127.0.0.1:8000/
```

---

# 8. Start the Frontend

Open a second terminal.

From the project root:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173/
```

---

# 🔗 Application Flow

```text
Browser
   │
   ▼
React Frontend
   │
   │ HTTP Request
   ▼
Django REST API
   │
   ▼
Chatbot View
   │
   ▼
RAG Manager
   │
   ▼
RAG Pipeline
   │
   ├──────────────► Retriever
   │                    │
   │                    ▼
   │                ChromaDB
   │                    │
   │                    ▼
   │              Relevant Chunks
   │
   ▼
Prompt Builder
   │
   ▼
Gemini LLM
   │
   ▼
Generated Answer
   │
   ▼
Django API
   │
   ▼
React Frontend
   │
   ▼
Student
```

---

# 💬 Example Usage

After starting the application, students can ask questions such as:

```text
What is a data structure?
```

```text
What is the time complexity of merge sort?
```

```text
What is hashing?
```

```text
Explain database normalization.
```

```text
What is a collision in hashing?
```

```text
Explain the concept of recursion.
```

The chatbot retrieves relevant information from the uploaded documents before generating the answer.

---

# 📌 Source-Grounded Answers

One of the important features of this project is source awareness.

For example:

```text
Student:
What is hashing?

AI:
Hashing is a technique used to map data to a fixed-size
value using a hash function...

Sources:
• lecture4_Hashing.pdf
• Study_Guide.docx
```

This makes it easier for students to verify where the information came from.

---

# 🚫 Handling Unknown Questions

The chatbot is designed not to simply invent an answer when the required information is missing.

For example:

```text
Student:
Who was the first person to walk on Mars?

AI:
I don't have enough information in the provided documents
to answer that.
```

This behavior helps reduce unsupported answers and keeps the chatbot focused on the provided academic material.

---

# 🧪 Experimental Results

The system was tested using a mixed collection of academic materials containing:

* PDF lecture files
* DOCX study material
* TXT notes
* XLSX course topics

The testing focused on:

| Test Area                 | Result      |
| ------------------------- | ----------- |
| PDF Loading               | ✅ Supported |
| DOCX Loading              | ✅ Supported |
| TXT Loading               | ✅ Supported |
| XLSX Loading              | ✅ Supported |
| Text Chunking             | ✅ Working   |
| Embedding Generation      | ✅ Working   |
| ChromaDB Storage          | ✅ Working   |
| Semantic Retrieval        | ✅ Working   |
| Gemini Answer Generation  | ✅ Working   |
| Conversation Context      | ✅ Working   |
| Source Information        | ✅ Supported |
| Unknown Question Handling | ✅ Supported |

The chatbot successfully combines document retrieval with LLM generation to answer questions from the provided course materials.

---

# 🧩 Challenges and Solutions

## 1. Processing Multiple Document Formats

### Challenge

Different document formats require different loading methods.

### Solution

A centralized `DocumentLoader` was created to handle:

```text
PDF
DOCX
TXT
XLSX
```

This keeps document processing organized and reusable.

---

## 2. Large Documents

### Challenge

Large documents cannot efficiently be sent directly to an LLM.

### Solution

The `TextSplitter` divides documents into smaller overlapping chunks before embedding.

---

## 3. Finding Relevant Information

### Challenge

Keyword search alone may not understand the meaning of a question.

### Solution

Semantic embeddings and ChromaDB are used to retrieve content based on similarity.

---

## 4. Hallucination

### Challenge

LLMs can generate information that is not present in the student's documents.

### Solution

A strict prompt was created that tells the model to answer using the retrieved context and clearly state when the required information is unavailable.

---

## 5. Maintaining Conversation Context

### Challenge

Follow-up questions require previous conversation information.

### Solution

Session-based conversation memory is maintained through the RAG pipeline and session manager.

---

## 6. PDF Processing Problems

### Challenge

Some PDFs can contain malformed or problematic internal structures.

### Solution

The ingestion system uses resilient document processing so that a problematic file does not unnecessarily stop the entire ingestion process.

---

# 🔐 Security Considerations

The project uses environment variables for sensitive configuration.

Example:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

The API key should never be written directly inside Python source files or committed to GitHub.

The `.env` file should remain in `.gitignore`.

---

# 📦 Main RAG Components

The core RAG implementation is organized into separate modules:

### `document_loader.py`

Responsible for loading:

```text
PDF
DOCX
TXT
XLSX
```

### `text_splitter.py`

Responsible for dividing documents into meaningful chunks.

### `embeddings.py`

Responsible for creating vector embeddings.

### `vectorstore.py`

Responsible for storing and searching embeddings using ChromaDB.

### `retriever.py`

Responsible for retrieving the most relevant chunks.

### `prompts.py`

Contains the system prompt and grounding rules.

### `llm.py`

Handles communication with the Gemini language model.

### `pipeline.py`

Connects the major RAG components into one workflow.

### `ingest.py`

Controls the complete document ingestion process.

---

# 🔗 Backend API

The Django backend provides the chatbot functionality through API endpoints.

Main functionality includes:

```text
/api/chat/
/api/clear/
```

### Chat Endpoint

The frontend sends a question to the backend.

```text
React
  ↓
POST /api/chat/
  ↓
Django
  ↓
RAG Pipeline
  ↓
Gemini
  ↓
Response
```

### Clear Endpoint

Used to clear the current conversation session.

```text
POST /api/clear/
```

---

# 🎨 Frontend

The frontend is built using:

```text
React
Vite
CSS
JavaScript
```

Main frontend files:

```text
frontend/
└── src/
    ├── assets/
    ├── App.jsx
    ├── index.css
    └── main.jsx
```

The interface focuses on providing a simple student-friendly chat experience.

---

# 📈 Why RAG Instead of Direct LLM Question Answering?

A normal LLM can answer general questions, but it may not know the student's private course material.

RAG adds an information retrieval layer.

```text
Direct LLM

Question
   ↓
LLM
   ↓
Answer
```

Whereas:

```text
RAG

Question
   ↓
Retrieve Course Material
   ↓
Relevant Context
   ↓
LLM
   ↓
Grounded Answer
```

This makes RAG more suitable for university-specific academic assistants.

---

# ⚖️ RAG Limitations

RAG is useful, but it is not perfect.

Possible limitations include:

* Poor document quality can affect answers.
* Incorrect chunking can reduce retrieval quality.
* Similarity search may retrieve irrelevant information.
* Large documents can increase ingestion time.
* LLM responses still depend on the quality of retrieved context.
* The current session memory is not designed as permanent chat-history storage.

---

# 🔮 Future Improvements

The following improvements can be added in future versions:

### 🔎 Better Retrieval

* Similarity-score threshold
* Re-ranking retrieved chunks
* Hybrid keyword + semantic search

### 🧠 Better Memory

* Store conversation history in a database
* Support persistent student accounts
* Restore previous conversations

### 📚 Better Document Management

* Incremental document ingestion
* Duplicate document detection
* Document deletion and update support
* Student-specific document collections

### 🤖 Better AI

* Query rewriting
* Multi-query retrieval
* Context compression
* Better citation tracking

### 🚀 Deployment

* Production ASGI server
* Docker support
* Cloud deployment
* Production database
* Authentication and authorization

---

# 📋 Internship Task Alignment

This project was developed as part of the **AI Engineering Internship — Intermediate Level**.

The assigned intermediate-level requirements include:

| Requirement        | Implementation               |
| ------------------ | ---------------------------- |
| AI Chatbot         | ✅ Student AI Assistant       |
| RAG                | ✅ Implemented                |
| LLM                | ✅ Google Gemini              |
| LangChain          | ✅ Used for RAG orchestration |
| ChromaDB           | ✅ Vector database            |
| Document Ingestion | ✅ Implemented                |
| Document Embedding | ✅ Implemented                |
| Vector Indexing    | ✅ Implemented                |
| Retrieval Pipeline | ✅ Implemented                |
| Prompt Engineering | ✅ Implemented                |
| Conversational QA  | ✅ Implemented                |
| PDF Support        | ✅                            |
| DOCX Support       | ✅                            |
| TXT Support        | ✅                            |
| Excel Support      | ✅                            |

---

# 📖 Documentation Coverage

The project documentation covers the required areas:

* Project Overview
* Objectives
* Problem Statement
* Proposed Solution
* System Architecture
* RAG Workflow
* Conversation State
* Methodology
* Technology Stack
* Project Structure
* Installation
* Execution
* API Flow
* Experimental Results
* Challenges and Solutions
* Future Improvements
* References

Additional architecture and technical diagrams can be maintained inside the `docs/` directory as the project documentation is expanded.

---

# 📚 References

* LangChain Documentation
  https://python.langchain.com/

* ChromaDB Documentation
  https://docs.trychroma.com/

* Django Documentation
  https://docs.djangoproject.com/

* React Documentation
  https://react.dev/

* Google Gemini API Documentation
  https://ai.google.dev/

* Sentence Transformers
  https://www.sbert.net/

* Retrieval-Augmented Generation
  https://arxiv.org/abs/2005.11401

---

# 👨‍💻 Author

<div align="center">

### Muzammil Ahmed

**Computer Science Undergraduate — AI Specialization**
**NED University of Engineering & Technology**

AI Engineering Intern
**Alphatron Technologies — Intermediate Level**

<br>

<a href="https://github.com/muzammilahmed321">
  <img src="https://img.shields.io/badge/GitHub-Muzammil%20Ahmed-181717?style=for-the-badge&logo=github&logoColor=white">
</a>

<br><br>

*Built with curiosity, continuous learning, and a lot of debugging.*

</div>

---

# ⭐ Project Summary

**Student AI Assistant** combines:

```text
University Course Material
          +
Document Processing
          +
Embeddings
          +
ChromaDB
          +
Semantic Retrieval
          +
Prompt Engineering
          +
Gemini
          +
Conversational Memory
          =
Student AI Assistant
```

The project demonstrates how **RAG, vector databases, LLMs, and modern web technologies** can be combined to create a practical AI application for students.

---

<div align="center">

### ✦ Learn from your documents. Ask questions naturally. Get grounded answers.

**Student AI Assistant — RAG-based Academic Chatbot**

</div>
