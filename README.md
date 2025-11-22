# Meeting Auditor: AI-Powered Semantic Search & Analytics

![Project Screenshot](./assets/arch_explain.png)

> **Architecture:** Local LLM (Llama 3.2) + Hybrid Storage (DuckDB + ChromaDB) + Whisper ASR
> **Goal:** Transform unstructured voice data into structured business insights (SQL) and semantic knowledge (Vector).

## The Problem
Corporate meetings generate massive amounts of unstructured data (audio). 
* **Business Question:** "What was the ROI of the weekly standup?" 
* **Engineering Challenge:** How to search for *concepts* ("latency issues") rather than just *keywords* ("slow"), while keeping data private and local.

## Architecture (First Principles)
This system is designed using a **Bi-Modal Memory System**:

1.  **The Ear (Ingestion):** `OpenAI Whisper (Base)` transcribes audio to text locally.
2.  **The Brain (Cognition):** `Llama 3.2 (3B)` extracts structured JSON (Summary, Sentiment, Action Items).
3.  **The Memory (Storage):**
    * **Left Brain (Facts):** `DuckDB` stores structured SQL data (dates, assignees, sentiment scores).
    * **Right Brain (Meaning):** `ChromaDB` stores vector embeddings for semantic search (RAG ready).

## Tech Stack
* **Language:** Python 3.11
* **LLM:** Ollama (Llama 3.2)
* **Vector Store:** ChromaDB
* **Analytical DB:** DuckDB
* **Audio Processing:** FFmpeg + Whisper

## How to Run
1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Setup Local LLM:**
    Download [Ollama](https://ollama.com/) and pull the model:
    ```bash
    ollama pull llama3.2:3b
    ```
3.  **Run the Auditor:**
    ```bash
    python src/main.py data/your_meeting.mp3
    ```
4.  **View Analytics:**
    Open `notebooks/dashboard.ipynb` to query the DuckDB and ChromaDB instances.

## 🔮 Future Roadmap (Scaling Strategy)
* **Orchestration:** Implement Airflow to watch an S3 bucket for auto-ingestion.
* **Diarization:** Add PyAnnote for speaker distinction (Who said what?).
* **Frontend:** Build a Streamlit UI for non-technical users.