# 🧬 Veda-Synth: The Sovereign AI Research Agent

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=Streamlit&logoColor=white)](https://streamlit.io)
[![MongoDB](https://img.shields.io/badge/MongoDB-Local-green)](https://www.mongodb.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **"Accelerating Scientific Discovery by removing the Human Bottleneck."**

**Veda-Synth** is an autonomous AI agent designed to discover novel scientific hypotheses by connecting dots between disjoint research domains (e.g., Quantum Physics and Plant Biology). Built on a **Sovereign AI Architecture**, it runs entirely on local infrastructure—eliminating the need for cloud vector databases and ensuring 100% data privacy.

---

## 🚀 Key Features

* **🧠 Autonomous Hypothesis Generation:** Automatically reads research papers from ArXiv and proposes novel solutions by cross-referencing mechanisms from one domain to solve problems in another.
* **🇮🇳 Sovereign RAG Architecture:** Unlike standard RAG systems that rely on American cloud vector DBs (Pinecone/Chroma Cloud), Veda-Synth uses a **Custom Vector Search Engine** built from scratch using **NumPy (Linear Algebra)** and **MongoDB**.
* **⚡ High-Performance Local Search:** Leverages in-memory matrix operations (Pandas/NumPy) to perform cosine similarity searches across thousands of papers in milliseconds.
* **🗣️ Inclusive Science:** Features a "Sovereign Access" layer that translates complex scientific outputs into **Hindi** (text + audio) to democratize access for rural researchers.

---

## 🏗️ Technical Architecture

The system is designed to be **Anti-Fragile** and **Cloud-Agnostic**.

```mermaid
graph TD
    A[ArXiv API] -->|Ingest| B(SentenceTransformer<br/>Local Embedding Model)
    B -->|Vectors & Metadata| C[(MongoDB Local)]
    
    User[User Dashboard] -->|Select Domains| D{Streamlit App}
    D -->|Query| E[NumPy Search Engine]
    
    C <-->|Fetch Data to RAM| E
    E -->|Retrieve Context| F[Llama-3-8b <br/> via Groq]
    
    F -->|Generate Hypothesis| D
    D -->|Translate & Speak| G[Deep-Translator + gTTS]
    G -->|Audio Output| User
