import pytest

from ai_engineering_starter_kit.data import clean_text, format_dataset_record


def test_clean_text_removes_extra_whitespace_and_truncates():
    result = clean_text(" hello\n\nworld   again ", max_chars=11)

    assert result == "hello world"


def test_format_dataset_record_includes_text_and_label():
    result = format_dataset_record(
        {"text": "This movie was excellent.", "label": 1},
        text_column="text",
        label_column="label",
    )

    assert "This movie was excellent." in result
    assert "Original label: 1" in result


def test_format_dataset_record_requires_text_column():
    with pytest.raises(ValueError):
        format_dataset_record({"body": "missing expected column"})
