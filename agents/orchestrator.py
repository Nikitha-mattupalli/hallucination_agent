from agents.answer_generator import generate_answer
from agents.hallucination_checker import check_hallucination
from agents.decision_agent import decide_action
from agents.prompt_repair_agent import repair_prompt

def run_agentic_flow(question: str):
    retry_count =0
    current_prompt = question

    while True:
        print("\n--- Generating Answer ---")
        answer = generate_answer(current_prompt)
        print("Answer:", answer)

        print("\n--- Checking for Hallucinations ---")
        hallucination_result = check_hallucination(current_prompt, answer)
        print("Hallucination Check Result:", hallucination_result)

        decision = decide_action(hallucination_result, retry_count)
        print("\nDecision:", decision)

        if decision["action"] == "ACCEPT":
            print("\n✅ Final Answer Accepted")
            return answer

        if decision["action"] == "ESCALATE":
            print("\n🚨 Escalated for human review")
            return None

        retry_count += 1
        print("\n🔁 Repairing Prompt...")
        current_prompt = repair_prompt(
            question=question,
            answer=answer,
            issue=hallucination_result["reason"]
        )
        print("New Prompt:", current_prompt)  