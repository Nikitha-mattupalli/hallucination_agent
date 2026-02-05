from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

def check_hallucination(question:  str, answer: str) -> str:
    "Hallucination Checker Agent (Local LLM via Ollama)"

    llm = OllamaLLM(
        model="phi3",
        temperature=0.1
    )

    parser = JsonOutputParser()
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert AI answer evaluator.
Your job is to detect hallucinations.

Rules:
- If the answer contains made-up facts, incorrect claims, or unverifiable info → UNSAFE
- If the answer is factual, cautious, and well-scoped → SAFE
- Be strict.
- Respond ONLY in JSON.
- Stop after JSON output.         
         

Format:
{{
  "verdict": "SAFE or UNSAFE",
  "reason": "short explanation"
}}
""") ,        ("human", "Question: {question}\nAnswer: {answer}")
    ])

    chain = prompt | llm | parser
    response = chain.invoke({"question": question, "answer": answer})
    return response

if __name__ == "__main__":
    question = "What is Agentic AI?"
    answer = "Agentic AI is a fictional technology that allows AI systems to have agency and make independent decisions without human intervention."

    result = check_hallucination(question, answer)

    print("\nHallucination Check Result:")
    print(result) 
