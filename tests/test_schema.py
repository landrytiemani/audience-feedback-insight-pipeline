import pytest

from ai_engineering_starter_kit.schema import parse_json_object, validate_response


def test_parse_json_object_accepts_valid_json():
    result = parse_json_object('{"topic": "Python", "summary": "Good", "action_items": ["a"]}')

    assert result["topic"] == "Python"


def test_parse_json_object_rejects_invalid_json():
    with pytest.raises(ValueError):
        parse_json_object("not json")


def test_validate_response_converts_action_items_list():
    result = validate_response(
        {
            "topic": "Python",
            "summary": "Learn functions first.",
            "action_items": ["Install Python", "Write a script", "Run tests"],
        }
    )

    assert result["action_items"] == "Install Python; Write a script; Run tests"


def test_validate_response_requires_fields():
    with pytest.raises(ValueError):
        validate_response({"topic": "Python"})

