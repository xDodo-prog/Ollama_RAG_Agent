from langchain_core.tools import tool
from pinecone_store import vectorstore

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)


@tool
def retrieve_context(query: str) -> str:
    """Retrieve relevant context from local documents stored in Pinecone."""

    docs = retriever.invoke(query)

    context = "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Unknown')}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )

    return context