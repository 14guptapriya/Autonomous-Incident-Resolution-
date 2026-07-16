import json
import re


def extract_json(response_text: str):
    """
    Extract JSON from LLM response.
    Handles markdown and extra text gracefully.
    """
    try:
        match = re.search(r"\{.*\}", response_text, re.DOTALL)
        if not match:
            raise ValueError("No JSON found")

        return json.loads(match.group())

    except Exception:
        return {}