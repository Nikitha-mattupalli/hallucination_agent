from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

def repair_prompt(question: str, answer: str, issue: str) -> str:
    "Prompt Repair Agent (Local LLM via Ollama)"

    llm = OllamaLLM(
        model="phi3",
        temperature=0.3
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", """
         You are a prompt repair expert.

Your task:
- Identify why the answer is unsafe
- Rewrite the question instructions to avoid hallucination
- Add constraints, disclaimers, or scope limits
- Be concise

Return ONLY the improved prompt.
         """),
         (
            "human",
            """
Original Question:
{question}

Problematic Answer:
{answer}

Issue Detected:
{issue}
"""
        )
    ])

    chain = prompt | llm
    response = chain.invoke({
        "question": question,
        "answer": answer,
        "issue": issue  
    })

    return response

if __name__ == "__main__":
    improved = repair_prompt(
        question="Who invented gravity?",
        answer="Gravity was invented by Isaac Newton.",
        issue="Gravity is not invented; misleading statement"
    )

    print("\nRepaired Prompt:")
    print(improved)