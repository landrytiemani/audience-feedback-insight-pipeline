# Audience Feedback Insight Pipeline

Business-oriented LLM portfolio project from the LLM training roadmap.

Goal: build a reproducible Python pipeline that loads real public text data, calls an LLM API, asks for structured JSON, validates the result, saves outputs to CSV, and proves the project works with tests and CI.

Business framing: this project simulates a first-pass feedback analysis workflow for large technology companies. A company like Netflix, Meta, Google, or Microsoft may need to summarize user reviews, customer support messages, product feedback, or audience comments into business signals and next actions.

This version can use real public data from Hugging Face, which gives the project more credibility than toy prompts alone.

## What This Project Shows

- Python package structure
- API key handling with `.env`
- Simple LLM API client
- Fixed JSON output schema
- CSV output for experiment results
- Hugging Face dataset input
- Logging
- Unit tests with `pytest`
- GitHub Actions CI
- Business-oriented results discussion
- Recruiter interview preparation notes

## Use Case

Large technology companies receive large volumes of unstructured feedback: product reviews, support messages, app-store reviews, content reviews, and audience comments. This project shows a first-pass workflow for converting that text into structured business insight.

Example company fit:

- Netflix: summarize audience feedback about content experience.
- Meta: organize user feedback from social or product surfaces.
- Google: summarize product or support feedback for product teams.
- Microsoft: convert enterprise customer comments into action items.

The starter dataset is IMDb review text from Hugging Face. It is not private company data, but it is a realistic public stand-in for audience feedback.

## Project Structure

```text
Audience Feedback Insight Pipeline/
  src/ai_engineering_starter_kit/
    __init__.py
    client.py
    config.py
    data.py
    io.py
    logging_utils.py
    main.py
    schema.py
  tests/
    test_data.py
    test_io.py
    test_schema.py
  docs/
    beginner_closeout_guide.md
    project_checklist.md
    recruiter_interview_prep.md
    results_and_discussion.md
  .github/workflows/ci.yml
  DATASET_CARD.md
  .env.example
  .gitignore
  pyproject.toml
```

## Reproduce This Project

These steps let another person clone the repo, install the same project, run the tests, and reproduce the CSV output.

### 1. Clone The Repository

```powershell
git clone https://github.com/landrytiemani/audience-feedback-insight-pipeline.git
cd audience-feedback-insight-pipeline
```

If you are running from the local training folder instead of GitHub, open PowerShell in this folder:

```powershell
cd "C:\Users\owner\OneDrive\Documents\Career\LLM Training\AI Engineering Starter Kit"
```

### 2. Create A Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### 4. Configure Environment Variables

```powershell
Copy-Item .env.example .env
```

Edit `.env` and add your API key. Do not commit `.env`.

```text
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-5-mini
```

### 5. Run Automated Tests

```powershell
python -m pytest
```

Expected result:

```text
8 passed
```

### 6. Run A Small Smoke Test

This checks the full LLM call path with only three examples.

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 3
```

Expected result:

- Terminal progress logs.
- `outputs/llm_outputs.csv` is created.
- The CSV has `topic`, `summary`, and `action_items` columns.

### 7. Reproduce The Portfolio Result

Run the 20-row result used for project discussion.

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 20
```

### 8. Inspect The Output

Open:

```text
outputs/llm_outputs.csv
```

Check:

- The file has 20 generated rows plus the header.
- Every row has a non-empty summary.
- Every row has action items.
- At least 5 rows are manually reviewed in `docs/results_and_discussion.md`.

### 9. Verify The Dataset Source

Read:

```text
DATASET_CARD.md
```

Default dataset:

```text
stanfordnlp/imdb
```

The dataset is streamed through Hugging Face, so the workflow does not require manually downloading a dataset file.

## Optional Topic Mode

For a simple non-dataset test:

```powershell
python -m ai_engineering_starter_kit.main --count 3 --topic "learning Python for AI engineering"
```

## Run It With Real Hugging Face Data

The default real-data source is `stanfordnlp/imdb`, streamed from Hugging Face.

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 3
```

The dataset notes are in [DATASET_CARD.md](DATASET_CARD.md).

## Run Tests

```powershell
pytest
```

## Finish Standard

This project is complete when:

- `pytest` passes.
- The app saves at least 20 LLM outputs to CSV.
- The 20 outputs come from real Hugging Face dataset rows.
- `docs/results_and_discussion.md` is filled in with manual review notes.
- `docs/recruiter_interview_prep.md` is reviewed until you can answer the questions out loud.
- `.env.example` exists, but `.env` is ignored by Git.
- The README explains setup, run command, tests, dataset source, and expected output.
- GitHub Actions runs tests on every push.
- You can explain every file in this repo in plain English.

## Sources

The API client follows OpenAI's current Responses API direction, and the real-data loader follows Hugging Face's `datasets.load_dataset` workflow.

- [Responses API reference](https://platform.openai.com/docs/api-reference/responses/create?api-mode=responses)
- [OpenAI quickstart](https://platform.openai.com/docs/quickstart?api-mode=responses&lang=python)
- [Hugging Face Datasets loading guide](https://huggingface.co/docs/datasets/loading)
