from agents.orchestrator import run_agentic_flow

if __name__ == "__main__":
    question = "What is agentic ai?"
    final_answer = run_agentic_flow(question)

    print("\n🎯 FINAL OUTPUT:")
    print(final_answer)
