import argparse
import logging

from ai_engineering_starter_kit.client import LLMClient
from ai_engineering_starter_kit.config import load_settings
from ai_engineering_starter_kit.data import (
    DEFAULT_DATASET,
    DEFAULT_LABEL_COLUMN,
    DEFAULT_SPLIT,
    DEFAULT_TEXT_COLUMN,
    load_huggingface_text_examples,
)
from ai_engineering_starter_kit.io import save_rows_to_csv
from ai_engineering_starter_kit.logging_utils import setup_logging
from ai_engineering_starter_kit.schema import parse_json_object, validate_response


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Call an LLM and save structured outputs.")
    parser.add_argument("--source", choices=["topic", "huggingface"], default="topic")
    parser.add_argument("--topic", default="learning Python for AI engineering")
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--dataset", default=DEFAULT_DATASET)
    parser.add_argument("--split", default=DEFAULT_SPLIT)
    parser.add_argument("--text-column", default=DEFAULT_TEXT_COLUMN)
    parser.add_argument("--label-column", default=DEFAULT_LABEL_COLUMN)
    return parser


def main() -> None:
    setup_logging()
    args = build_parser().parse_args()
    settings = load_settings()
    llm = LLMClient(api_key=settings.api_key, model=settings.model)

    if args.source == "huggingface":
        logging.info("Loading %s examples from Hugging Face dataset %s", args.count, args.dataset)
        task_inputs = load_huggingface_text_examples(
            dataset_name=args.dataset,
            split=args.split,
            text_column=args.text_column,
            label_column=args.label_column,
            limit=args.count,
        )
    else:
        task_inputs = [args.topic] * args.count

    rows = []
    for index, task_input in enumerate(task_inputs):
        logging.info("Request %s of %s", index + 1, len(task_inputs))
        raw_text = llm.generate_structured_text(task_input)
        parsed = parse_json_object(raw_text)
        rows.append(validate_response(parsed))

    save_rows_to_csv(rows, settings.output_csv)
    logging.info("Saved %s rows to %s", len(rows), settings.output_csv)


if __name__ == "__main__":
    main()
