# 🏥 Healthcare AI Chatbot

An AI-powered Healthcare Assistant built using Streamlit, OpenRouter LLM, Retrieval-Augmented Generation (RAG), and FAISS.

This chatbot answers general healthcare-related questions while ensuring user safety through prompt guardrails and emergency detection.

> ⚠️ Disclaimer:
> This application is for educational purposes only and should not replace professional medical advice.

---

# Features

- AI-powered healthcare chatbot
- General healthcare questions
- Healthy lifestyle suggestions
- Nutrition guidance
- Preventive healthcare
- First-aid information
- Context-aware conversations
- Chat history
- Retrieval-Augmented Generation (RAG)
- FAISS Vector Database
- WHO & CDC knowledge base
- Emergency detection
- Safety guardrails
- Source citation
- Clean Streamlit UI

---

# Tech Stack

Frontend

- Streamlit

Backend

- Python

LLM

- OpenRouter API
- GPT OSS 20B (Free)

RAG

- Sentence Transformers
- FAISS

Knowledge Base

- WHO PDF Documents
- CDC PDF Documents

---

# Project Structure

```
healthcare-ai-chatbot/

│── app.py

│── build_index.py

│── requirements.txt

│── README.md

│

├── chatbot/

│ ├── llm.py

│ ├── rag.py

│ ├── prompts.py

│ ├── safety.py

│ ├── memory.py

│ └── utils.py

│

├── data/

│ ├── who_healthy_diet.pdf

│ ├── cdc_first_aid.pdf

│ └── ...

│

├── vector_store/

│ ├── healthcare.index

│ └── chunks.pkl

│

└── .env
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd healthcare-ai-chatbot
```

## Create Virtual Environment

```bash
python -m venv venv
```

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create .env

```
OPENROUTER_API_KEY=your_api_key_here
```

---

## Build Vector Database

```bash
python build_index.py
```

---

## Run Application

```bash
python -m streamlit run app.py
```

---

# How it Works

1. User enters a healthcare question.
2. Safety guardrails check the query.
3. FAISS retrieves relevant medical context.
4. Retrieved context is combined with the prompt.
5. OpenRouter LLM generates a response.
6. Chat history is maintained.
7. Sources and disclaimer are displayed.

---

# Safety Features

- Emergency detection
- Harmful prompt blocking
- No medical diagnosis
- No prescription generation
- Educational responses only

---

# Future Improvements

- Voice Assistant
- Medical Image Understanding
- Multi-language Support
- User Authentication
- FastAPI Backend
- Database Storage

---

# Author

Vikrant Singh Parihar

AI Engineer Technical Assignment
