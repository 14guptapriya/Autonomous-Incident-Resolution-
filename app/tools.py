# app/tools.py

def read_logs(alert):
    """
    Simulates reading logs from a monitoring/logging system.
    """

    alert = alert.lower()

    if "database" in alert:
        return {
            "status": "success",
            "logs": """
ERROR: Database Connection Timeout
Connection Refused
Retry Count: 2
Database Server: db-prod-01
"""
        }

    elif "schema" in alert:
        return {
            "status": "success",
            "logs": """
ERROR: Schema Validation Failed
Missing Column: customer_id
ETL Job Stopped
"""
        }

    elif "api" in alert:
        return {
            "status": "success",
            "logs": """
ERROR: HTTP 429
External API Rate Limit Exceeded
Request Failed
"""
        }

    elif "authentication" in alert:
        return {
            "status": "success",
            "logs": """
ERROR: Invalid Authentication Token
User Access Denied
"""
        }

    elif "network" in alert:
        return {
            "status": "success",
            "logs": """
ERROR: Network Timeout
Packet Loss Detected
Gateway Unreachable
"""
        }

    else:
        return {
            "status": "success",
            "logs": "Generic System Logs"
        }


# --------------------------------------------------


def search_runbook(issue):
    """
    Simulates retrieving recovery instructions.
    """

    return {
        "status": "success",
        "runbook": f"Recommended recovery steps for: {issue}"
    }


# --------------------------------------------------


def retry_pipeline():
    """
    Simulates restarting the failed pipeline.
    """

    return {
        "status": "success",
        "message": "Pipeline restarted successfully."
    }


# --------------------------------------------------


def restart_service():
    """
    Simulates restarting a service.
    """

    return {
        "status": "success",
        "message": "Service restarted successfully."
    }


# --------------------------------------------------


def notify_engineer(issue):
    """
    Simulates notifying the on-call engineer.
    """

    return {
        "status": "success",
        "message": f"Engineer notified regarding '{issue}'."
    }


# --------------------------------------------------


def escalate():
    """
    Simulates escalation.
    """

    return {
        "status": "success",
        "message": "Incident escalated for manual investigation."
    }