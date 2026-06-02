from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from retriever import retrieve_context

model = ChatOllama(model="llama3.1", temperature=0)

system_prompt = """
You are a helpful assistant.
Use the retrieve_context tool to get the context of the question.
Answer the question based on the context.
If the question is not related to the context, say "I don't know".
"""

agent = create_agent(
    model=model,
    tools=[retrieve_context],
    system_prompt=system_prompt,
)


def run_agent(question: str):
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return response["messages"][-1].content