# 🧠 Hybrid Chatbot (Local RAG)

A **local, privacy-first, hybrid AI chatbot** that combines the power of a **local Large Language Model (LLM)** with **custom local documents** to **extend the model’s knowledge beyond its original training**.

This project demonstrates a **Retrieval-Augmented Generation (RAG)** architecture, where a base LLM is dynamically enhanced using **local data**, making the system **more capable, contextual, and controllable** without retraining the model.

---

## 🚀 Why This Project Matters

Traditional LLMs:
- Are limited to their training data
- Cannot access private or custom knowledge

This project introduces a **hybrid model approach**:
- 🧠 Uses a **local LLM (Ollama)**
- 📄 Retrieves answers from **your own documents**
- 🔄 Falls back to **general knowledge** when no document match exists

➡️ This effectively **increases the model’s capacity** by attaching external knowledge at runtime.

---

## 🧩 Architecture Overview

User Question  
→ Vector Search (Chroma DB)  
→ Context Answer **or** General Knowledge  

---

## 📂 Project Structure

Hybrid-Chatbot/
- knowledge_base/   (your text files)
- vector_db/        (auto-generated)
- ingest.py
- app.py
- requirements.txt
- README.md

---

## 🛠 Requirements

- Python 3.10+
- Git
- Ollama

---

## 🔧 Installation

```bash
git clone <repo-url>
cd Hybrid-Chatbot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🤖 Install Ollama Model

```bash
ollama pull gemma:2b
```

---

## 📄 Add Your Data

Put `.txt` files into:

```
knowledge_base/
```

---

## 🧠 Build Vector Database

```bash
python ingest.py
```

---

## 💬 Run Chatbot

```bash
streamlit run app.py
```

Open: http://localhost:8501

---

## 📦 .gitignore

```
venv/
vector_db/
.env
__pycache__/
```

---

## 📜 requirements.txt

```
streamlit
langchain
langchain-community
langchain-text-splitters
chromadb
sentence-transformers
ollama
```

---

## 👤 Author

**Imran Khaliq**  
Local AI • RAG • LangChain • Ollama
