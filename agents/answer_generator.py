from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

def generate_answer(question: str) -> str:
    """
    Day-1 Answer Generator Agent (Local LLM via Ollama)
    """

    llm = OllamaLLM(
        model="phi3",
        temperature=0.9
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful, factual AI assistant. Answer clearly."),
        ("human", "{question}")
    ])

    chain = prompt | llm

    response = chain.invoke({"question": question})

    return response


if __name__ == "__main__":
    question = "What is Agentic AI?"
    answer = generate_answer(question)

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(answer)

