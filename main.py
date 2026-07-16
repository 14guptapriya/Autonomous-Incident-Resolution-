from app.workflow import graph
from app.evaluation import save_results


alert = """
ALERT

Pipeline : Sales_ETL

Status : FAILED

Reason :

Database Connection Timeout
"""


for model in ["qwen", "llama"]:

    print("=" * 60)
    print(model.upper())
    print("=" * 60)

    state = {

        "alert": alert,

        "incident_type": "",

        "logs": "",

        "root_cause": "",

        "recovery_plan": "",

        "execution_result": "",

        "trajectory": [],
    }

    final_state = graph.invoke(

        state,

        config={
            "configurable": {
                "model": model
            }
        }

    )

    print(final_state)

    save_results(
        model,
        final_state,
    )

from app.benchmark import generate_metrics

metrics = generate_metrics(
    final_state,
    model,
)

print(metrics)