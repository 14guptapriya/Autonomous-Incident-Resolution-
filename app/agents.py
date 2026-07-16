from app.tools import (
    escalate,
    read_logs,
    restart_service,
    retry_pipeline,
    notify_engineer,
)

from app.prompts import (
    CLASSIFIER_PROMPT,
    ROOT_CAUSE_PROMPT,
    RECOVERY_PROMPT,
)

from app.llm_factory import get_llm
from app.utils import extract_json


# -----------------------------
# Helper Function
# -----------------------------

import time

def log_step(
    state,
    agent,
    input_data,
    output_data,
    tool=None,
    status="Success",
    execution_time=0.0,
):

    if "trajectory" not in state:
        state["trajectory"] = []

    state["trajectory"].append(
        {
            "step": len(state["trajectory"]) + 1,
            "agent": agent,
            "tool": tool,
            "input": input_data,
            "output": output_data,
            "status": status,
            "execution_time": round(execution_time, 3),
        }
    )


# -----------------------------
# Agent 1
# Incident Classification
# -----------------------------

def incident_classifier(state, config):

    model = config["configurable"]["model"]

    llm = get_llm(model)

    prompt = f"""
{CLASSIFIER_PROMPT}

Alert:

{state['alert']}
"""

    start = time.perf_counter()

    response = llm.invoke(prompt)

    execution_time = time.perf_counter() - start

    result = extract_json(response.content)

    state["incident_type"] = result.get(
    "incident_type",
    "Unknown"
)

    log_step(
        state,
        "Incident Classifier",
        state["alert"],
        state["incident_type"],
        status="Success",
        execution_time=execution_time,
    )

    return state


# -----------------------------
# Agent 2
# Log Analysis
# -----------------------------

def log_analysis(state):

    logs = read_logs(state["alert"])


    state["logs"] = logs["logs"]

    log_step(
        state,
        "Log Analysis",
        state["alert"],
        output_data=state["logs"], 
        tool="read_logs",
        status=logs["status"]
    )

    return state


# -----------------------------
# Agent 3
# Root Cause Analysis
# -----------------------------

def root_cause_agent(state, config):

    model = config["configurable"]["model"]

    llm = get_llm(model)

    prompt = f"""
{ROOT_CAUSE_PROMPT}

Incident Type:

{state['incident_type']}

Logs:

{state['logs']}
"""

    start = time.perf_counter()

    response = llm.invoke(prompt)

    execution_time = time.perf_counter() - start

    result = extract_json(response.content)

    state["root_cause"] = result.get(
    "root_cause",
    "Unknown")

    log_step(
        state,
        "Root Cause Analysis",
        state["logs"],
        state["root_cause"],
        status = "Success" if result else "Failed",
        execution_time=execution_time,
    )

    return state


# -----------------------------
# Agent 4
# Recovery Planner
# -----------------------------

def recovery_planner(state, config):

    model = config["configurable"]["model"]

    llm = get_llm(model)

    prompt = f"""
{RECOVERY_PROMPT}

Root Cause:

{state['root_cause']}
"""

    start = time.perf_counter()

    response = llm.invoke(prompt)

    execution_time = time.perf_counter() - start


    result = extract_json(response.content)

    state["recovery_plan"] = result.get(
    "recovery_plan",
    "Escalate"
)

    log_step(
        state,
        "Recovery Planner",
        state["root_cause"],
        state["recovery_plan"],
        status = "Success" if result else "Failed",
        execution_time=execution_time,

    )

    return state


# -----------------------------
# Agent 5
# Execution Agent
# -----------------------------

def execution_agent(state):

    ACTION_MAP = {
        "Retry Pipeline": retry_pipeline,
        "Restart Service": restart_service,
        "Notify Engineer": lambda: notify_engineer(state["root_cause"]),
        "Escalate": escalate,
    }

    action = ACTION_MAP.get(
        state["recovery_plan"],
        escalate,
    )

    result = action()

    state["execution_result"] = result["message"]

    log_step(
        state,
        "Execution Agent",
        state["recovery_plan"],
        state["execution_result"],
        tool=action.__name__ if hasattr(action, "__name__") else "notify_engineer",
        status=result["status"],
    )

    return state