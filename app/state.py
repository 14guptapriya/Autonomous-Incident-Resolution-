from typing import TypedDict, List


class IncidentState(TypedDict):
    alert: str
    incident_type: str
    logs: str
    root_cause: str
    recovery_plan: str
    execution_result: str
    trajectory: List[dict]