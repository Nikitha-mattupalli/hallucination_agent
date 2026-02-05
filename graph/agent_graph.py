from typing import TypedDict, Optional
from agents.answer_generator import generate_answer
from agents.hallucination_checker import check_hallucination
from agents.decision_agent import decide_action
from agents.prompt_repair_agent import repair_prompt  
from langgraph.graph import StateGraph, END  
from observability.logger import log_event
import time

class AgentState(TypedDict):
    """Represents the state of an agent in the graph."""
    question: str
    answer: Optional[str]
    hallucination_result: Optional[str]
    decision: Optional[str]
    retry_count: int

def answer_node(state: AgentState) -> AgentState:
    """Node for generating an answer."""
    start = time.time()
    answer =  generate_answer(state["question"])
    state["answer"] = answer
    log_event("answer_generated", {
        "question": state["question"],
        "answer": answer,
        "duration": round(time.time() - start, 2)
    })
    return state

def hallucination_node(state: AgentState) -> AgentState:
    """Node for checking hallucinations."""
    hallucination_result = check_hallucination(state["question"], state["answer"])
    state["hallucination_result"] = hallucination_result

    log_event("hallucination_checked", {
        "verdict": hallucination_result["verdict"],
        "reason": hallucination_result["reason"]
    })
    return state

def decision_node(state: AgentState) -> AgentState:
    """Node for making a decision based on hallucination check."""
    decision = decide_action(state["hallucination_result"], state["retry_count"])
    state["decision"] = decision

    log_event("decision_made", {
        "action": decision["action"],
        "retry_count": state["retry_count"]
    })
    return state

def repair_node(state: AgentState) -> AgentState:
    """Node for repairing the prompt if needed."""
    new_prompt = repair_prompt(
        question=state["question"],
        answer=state["answer"],
        issue=state["hallucination_result"]["reason"]
    )

    log_event("prompt_repaired", {
        "issue": state["hallucination_result"]["reason"],
    })
    state["question"] = new_prompt
    state["retry_count"] += 1
    return state

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("answer", answer_node)
    graph.add_node("hallucination", hallucination_node)
    graph.add_node("decision", decision_node)
    graph.add_node("repair", repair_node)

    graph.set_entry_point("answer")

    graph.add_edge("answer", "hallucination")
    graph.add_edge("hallucination", "decision")

    graph.add_conditional_edges(
        "decision",
        lambda state: state["decision"]["action"],
        {
            "ACCEPT": END,
            "ESCALATE": END,
            "RETRY": "repair"
        }
    )

    graph.add_edge("repair", "answer")

    return graph.compile()
