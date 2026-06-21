#  Persona Adaptive Customer Support Agent

## Project Overview
This project is an AI-powered customer support system that adapts responses based on user persona using LLMs and Retrieval-Augmented Generation (RAG).  
It detects whether the user is a Technical Expert, Frustrated User, or Business Executive and responds accordingly.  
It also escalates complex issues to a human agent.

---

## Features

- Persona Detection (Technical / Frustrated / Business)
- RAG-based Knowledge Retrieval
- Context-aware AI Responses
- Automatic Escalation Logic
- Human Handoff Summary
- Streamlit UI Chat Interface

---

## Tech Stack

- Python 3.11+
- Streamlit
- Sentence Transformers
- PyPDF
- NumPy
- Scikit-learn
- Dotenv

---

## Architecture

User Query  
→ Persona Detection  
→ RAG Retrieval (Vector Search)  
→ Context Injection  
→ Response Generation  
→ Escalation Check  
→ Human Handoff (if needed)

---

## 📁 Project Structure
