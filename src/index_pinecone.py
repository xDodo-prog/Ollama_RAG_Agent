from pinecone_store import vectorstore
from load_documents import load_documents
from split_documents import split_documents


def index_documents():
    documents = load_documents("documents")
    chunks = split_documents(documents)

    vectorstore.add_documents(chunks)

    print(f"{len(chunks)} chunks envoyés vers Pinecone.")


if __name__ == "__main__":
    index_documents()
