# Slide 1

# Healthcare AI Chatbot

AI Engineer Technical Assignment

Submitted By

Vikrant Singh Parihar

---

## Technologies

- Python
- Streamlit
- OpenRouter
- GPT OSS 20B
- FAISS
- Sentence Transformers

---

# Slide 2

## System Architecture

User

↓

Streamlit UI

↓

Safety Guardrails

↓

FAISS Retriever

↓

WHO + CDC PDFs

↓

Prompt Builder

↓

OpenRouter LLM

↓

Healthcare Response

↓

Conversation History

---

# Slide 3

## Workflow

User Question

↓

Safety Check

↓

Retrieve Context

↓

Prompt Engineering

↓

LLM

↓

Answer

↓

Disclaimer

---

# Slide 4

## Prompt Engineering

System Prompt

+

Healthcare Context

+

Conversation History

+

Current Question

↓

LLM

↓

Healthcare Response

---

## Safety

- No Diagnosis
- No Prescription
- Emergency Detection
- Educational Responses
- Source Citation

---

# Slide 5

## Challenges

- Hallucinations
- Medical Safety
- API Limits
- Context Retrieval

## Solutions

- RAG
- FAISS
- Prompt Engineering
- Guardrails

## Future Work

- Voice Chat
- FastAPI
- Authentication
- Multilingual