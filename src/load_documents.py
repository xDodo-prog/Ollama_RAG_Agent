"""Load PDF documents from a folder path."""

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


def load_documents(foder_path: str):
    """Load all PDF files from a folder and return their LangChain documents."""
    documents = []
    
    for pdf_file in Path(foder_path).glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        docs = loader.load()
        
        for doc in docs:
            doc.metadata["source"] = pdf_file.name
            
        documents.extend(docs)
        
    return documents