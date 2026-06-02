# Ollama RAG Agent with Pinecone

This project is a local RAG agent that uses local PDF documents as a knowledge base.  
The agent is powered by **Ollama** for the LLM and uses **Pinecone** as the vector database to store and retrieve document embeddings.

## Project Overview

The goal of this project is to build an AI agent capable of answering questions based on local documents.

The workflow is:

```text
Local PDF documents
        ↓
Document loading
        ↓
Text splitting
        ↓
Embeddings generation
        ↓
Pinecone vector database
        ↓
Retriever
        ↓
Ollama-based AI agent
        ↓
Answer generation