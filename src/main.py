from agent_langchain import run_agent


if __name__ == "__main__":
    
    question = "candidate education level"
    
    answer = run_agent(question)
    
    print("\nReponse de l'agent :")
    print(answer)
