import json
import os


def generate_metrics(state, model_name):

    trajectory = state["trajectory"]

    metrics = {
        "model": model_name,
        "total_agents": len(trajectory),
        "tool_calls": sum(
            1 for step in trajectory
            if step["tool"] is not None
        ),
        "successful_steps": sum(
            1 for step in trajectory
            if step["status"].lower() == "success"
        ),
        "failed_steps": sum(
            1 for step in trajectory
            if step["status"].lower() != "success"
        ),
        "total_execution_time": round(
            sum(step["execution_time"] for step in trajectory),
            3,
        ),
        "final_action": state["recovery_plan"],
        "execution_result": state["execution_result"],
    }

    os.makedirs("outputs", exist_ok=True)

    with open(
        f"outputs/{model_name}_metrics.json",
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(metrics, f, indent=4)

    return metrics