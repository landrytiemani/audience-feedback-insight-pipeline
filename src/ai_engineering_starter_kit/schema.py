import json
from typing import Any


REQUIRED_FIELDS = ("topic", "summary", "action_items")


def parse_json_object(raw_text: str) -> dict[str, Any]:
    try:
        value = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Model output was not valid JSON: {exc}") from exc

    if not isinstance(value, dict):
        raise ValueError("Model output must be a JSON object.")

    return value


def validate_response(value: dict[str, Any]) -> dict[str, str]:
    missing = [field for field in REQUIRED_FIELDS if field not in value]
    if missing:
        raise ValueError(f"Missing required field(s): {', '.join(missing)}")

    topic = str(value["topic"]).strip()
    summary = str(value["summary"]).strip()
    action_items = value["action_items"]

    if isinstance(action_items, list):
        action_items_text = "; ".join(str(item).strip() for item in action_items)
    else:
        action_items_text = str(action_items).strip()

    if not topic or not summary or not action_items_text:
        raise ValueError("topic, summary, and action_items must not be empty.")

    return {
        "topic": topic,
        "summary": summary,
        "action_items": action_items_text,
    }

