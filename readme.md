# KrishiSahay

AI-Powered Agricultural Query Resolution System

# Project Overview

KrishiSahay is a smart agricultural assistant that helps farmers get crop-related guidance using AI.

Current Version:
- FastAPI backend
- /ask endpoint
- Structured JSON response
- Rule-based response system (temporary)

Upcoming Upgrade:
- RAG (Retrieval-Augmented Generation)
- FAISS for vector search
- Intelligent AI-based responses

# Tech Stack

- Python
- FastAPI
- Uvicorn
- Git & GitHub

# How to Run Backend

1. Clone repository
2. Navigate to Backend folder
3. Create virtual environment:
   python -m venv venv
4. Activate:
   venv\Scripts\activate
5. Install dependencies:
   pip install -r requirements.txt
6. Run server:
   uvicorn main:app --reload

Open:
http://127.0.0.1:8000/docs