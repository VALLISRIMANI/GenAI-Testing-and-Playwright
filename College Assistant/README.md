# RAG-Based College Assistant

An AI-powered College Assistant that answers college-related
questions using information from provided documents.

The application uses Retrieval-Augmented Generation (RAG),
Google Gemini and Streamlit to provide an interactive
chatbot interface.

## Features

- Loads and processes multiple text documents.
- Splits documents into smaller chunks.
- Generates embeddings using Hugging Face.
- Stores and retrieves embeddings using ChromaDB.
- Generates context-based answers using Google Gemini.
- Provides an interactive Streamlit chatbot interface.
- Maintains chat history during the session.
- Supports Markdown-formatted responses.
- Provides an option to clear chat history.

## Technologies Used

- Python
- Streamlit
- LangChain
- Google Gemini
- Hugging Face Embeddings
- ChromaDB
- Python-dotenv

## Application Workflow

![Application Workflow](app_workflow.svg)

## Setup and Execution

### 1. Install dependencies

pip install -r requirements.txt

### 2. Configure environment variables

Create a .env file with:

GOOGLE_API_KEY=your_api_key
GEMINI_MODEL=your_model_name

### 3. Ingest documents

python app/ingest.py

### 4. Run the application

streamlit run app/main.py

Open http://localhost:8501 in your browser.

## Purpose

This project was developed to understand RAG architecture,
document ingestion, text chunking, embeddings, vector
databases, information retrieval, LLM integration and
building interactive AI applications using Streamlit.