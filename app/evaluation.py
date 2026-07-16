import json
import os

def save_results(model_name, state):
    os.makedirs("outputs", exist_ok=True)

    successful_tools = sum(
        1 for step in state["trajectory"]
        if step["tool"] is not None and step["status"] == "Success"
    )

    total_time = sum(
        step["execution_time"]
        for step in state["trajectory"]
    )

    report = {
        "model": model_name,
        "summary": {
            "total_agents": len(state["trajectory"]),
            "tool_calls": successful_tools,
            "execution_time": round(total_time, 3),
            "final_action": state["recovery_plan"],
            "execution_result": state["execution_result"],
        },
        "trajectory": state["trajectory"],
    }

    with open(
        f"outputs/{model_name}.json",
        "w",
        encoding="utf-8",
    ) as f:
        json.dump(report, f, indent=4)