def decide_action(hallucination_result: dict, retry_count: int, max_retries: int = 1) -> dict:
    "Decision Agent"

    verdict = hallucination_result.get("verdict", "UNSAFE")

    if verdict =="SAFE":
        return{
            "action": "ACCEPT",
            "reason": "The answer is verified as SAFE." 
        }
    
    if verdict == "UNSAFE" and retry_count <max_retries:
        return{
            "action": "RETRY",
            "reason": "The answer is UNSAFE. Retrying to generate a better answer." 
        }
    
    return {
        "action": "ESCALATE",
        "reason": "The answer is UNSAFE and maximum retries reached."
    }

if __name__ == "__main__":
    # Simulate scenarios
    safe_case = {"verdict": "SAFE", "reason": "Well scoped"}
    unsafe_case = {"verdict": "UNSAFE", "reason": "Made-up facts"}

    print(decide_action(safe_case, retry_count=0))
    print(decide_action(unsafe_case, retry_count=0))
    print(decide_action(unsafe_case, retry_count=1))
 




