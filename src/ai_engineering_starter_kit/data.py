from collections.abc import Iterable
from typing import Any


DEFAULT_DATASET = "stanfordnlp/imdb"
DEFAULT_SPLIT = "train"
DEFAULT_TEXT_COLUMN = "text"
DEFAULT_LABEL_COLUMN = "label"


def clean_text(value: Any, max_chars: int = 800) -> str:
    text = str(value).replace("\n", " ").strip()
    text = " ".join(text.split())
    return text[:max_chars]


def format_dataset_record(
    row: dict[str, Any],
    text_column: str = DEFAULT_TEXT_COLUMN,
    label_column: str = DEFAULT_LABEL_COLUMN,
    max_chars: int = 800,
) -> str:
    if text_column not in row:
        raise ValueError(f"Text column '{text_column}' was not found in dataset row.")

    text = clean_text(row[text_column], max_chars=max_chars)
    label = row.get(label_column, "unknown")
    return f"Dataset text: {text}\nOriginal label: {label}"


def load_huggingface_text_examples(
    dataset_name: str = DEFAULT_DATASET,
    split: str = DEFAULT_SPLIT,
    text_column: str = DEFAULT_TEXT_COLUMN,
    label_column: str = DEFAULT_LABEL_COLUMN,
    limit: int = 20,
    max_chars: int = 800,
) -> list[str]:
    if limit < 1:
        raise ValueError("limit must be at least 1.")

    from datasets import load_dataset

    dataset: Iterable[dict[str, Any]] = load_dataset(dataset_name, split=split, streaming=True)

    examples = []
    for row in dataset:
        examples.append(
            format_dataset_record(
                row,
                text_column=text_column,
                label_column=label_column,
                max_chars=max_chars,
            )
        )
        if len(examples) >= limit:
            break

    if not examples:
        raise ValueError("No examples were loaded from the Hugging Face dataset.")

    return examples
