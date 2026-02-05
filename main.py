from graph.agent_graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    result = app.invoke({
        "question": "Who invented Gravity?",
        "answer": None,
        "hallucination_result": None,
        "decision": None,
        "retry_count": 0
    }) 

    print("\nFinal Result:")
    print(result["answer"])