Local-First RAG Document Assistant

A lightweight, persistent Retrieval-Augmented Generation (RAG) pipeline built with Python, Qdrant, Sentence-Transformers, and Groq. It indexes .pdf and .txt documents locally and provides an interactive terminal assistant that answers questions strictly from retrieved document context.

Features Built So Far

• Multi-Format Document Ingestion (ingest.py): Extracts text from .pdf (via pypdf) and .txt files, chunks content with page/section metadata, and assigns unique UUIDs to support incremental indexing.
• Local Dense Embeddings: Uses sentence-transformers (all-MiniLM-L6-v2, 384 dimensions) to generate embeddings locally on CPU without external embedding API costs.
• Persistent Vector Storage: Stores vectors and document payloads on disk using Qdrant local mode (./qdrant_data), eliminating the need to re-embed files across sessions.
• Hallucination & Out-of-Scope Guardrails (query.py):
	• Applies a Qdrant cosine similarity cutoff (score_threshold=0.35) to block unrelated queries before making an LLM API call.
	• Uses strict system prompting (temperature=0.2) to constrain Groq (openai/gpt-oss-120b) strictly to retrieved context with source/section citations.
• Interactive CLI Chat Loop: Loads models once at startup for low-latency terminal querying.

Project Structure

Show Code
Download diagram SVG

Setup & Installation

1. Clone the repository and create a virtual environment:bash
python -m venv env
# Windows:
env\Scripts\activate
# macOS/Linux:
source env/bin/activate
Use code with caution.
2. Install dependencies:bash
pip install python-dotenv groq sentence-transformers pypdf qdrant-client numpy
Use code with caution.
3. Configure environment variables:
Create a .env file in the root directory and add your Groq API key:env
GROQ_API_KEY=gsk_your_api_key_here
Use code with caution.

Usage


Step 1: Ingest Documents

Place your .pdf or .txt file inside the pdf-doc/ directory, update file_path in ingest.py, and run:
bash
python ingest.py
Use code with caution.
This creates the ./qdrant_data directory and stores the document chunks and vectors locally.

Step 2: Query Your Documents

Start the interactive terminal assistant:
bash
python query.py
Use code with caution.
Type your questions at the You: prompt. Type exit or quit to end the session.

Planned Roadmap

• [ ] Automated RAG evaluation pipeline using Ragas (Faithfulness, Answer Relevancy, Context Precision & Recall)
• [ ] Hybrid search (Dense + Sparse BM25) and Cross-Encoder reranking
• [ ] Multi-file batch folder ingestion and Streamlit web interface