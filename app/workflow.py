from langgraph.graph import StateGraph, END

from app.state import IncidentState

from app.agents import (
    incident_classifier,
    log_analysis,
    root_cause_agent,
    recovery_planner,
    execution_agent,
)


builder = StateGraph(IncidentState)


# ------------------------
# Add Nodes
# ------------------------

builder.add_node(
    "Incident Classifier",
    incident_classifier,
)

builder.add_node(
    "Log Analysis",
    log_analysis,
)

builder.add_node(
    "Root Cause Analysis",
    root_cause_agent,
)

builder.add_node(
    "Recovery Planner",
    recovery_planner,
)

builder.add_node(
    "Execution Agent",
    execution_agent,
)


# ------------------------
# Flow
# ------------------------

builder.set_entry_point(
    "Incident Classifier"
)

builder.add_edge(
    "Incident Classifier",
    "Log Analysis",
)

builder.add_edge(
    "Log Analysis",
    "Root Cause Analysis",
)

builder.add_edge(
    "Root Cause Analysis",
    "Recovery Planner",
)

builder.add_edge(
    "Recovery Planner",
    "Execution Agent",
)

builder.add_edge(
    "Execution Agent",
    END,
)


graph = builder.compile()