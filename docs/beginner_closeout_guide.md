# Beginner Guide To Closing Project 1

This guide is based on Phase 0 and the portfolio track in your training roadmap.

The first project is not about building a complex AI app. It is about proving you can build like an engineer: clean folder, repeatable setup, safe API key handling, real data input, tests, CI, a useful README, and a business discussion recruiters can understand.

## Step 1: Understand The Project In One Sentence

You are building a small Python app that loads real text examples from Hugging Face, asks an LLM for structured business feedback analysis, checks that the JSON has the fields you expect, and saves the results into a CSV file.

If you can explain that clearly, you understand the project goal.

## Step 2: Set Up The Environment

Open PowerShell:

```powershell
cd "C:\Users\owner\OneDrive\Documents\Career\LLM Training\AI Engineering Starter Kit"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

What this means:

- `.venv` keeps this project's Python packages separate.
- `pip install -e ".[dev]"` installs the project plus test tools.
- If this fails, fix setup before touching the AI code.

## Step 3: Add Your API Key Safely

Run:

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace `replace_me` with your API key.

Important rule: `.env` contains secrets, so it is ignored by Git. Commit `.env.example`, never `.env`.

## Step 4: Run Tests Before The App

Run:

```powershell
pytest
```

Why this comes first:

- Tests check the boring parts before you spend money on API calls.
- The current tests validate dataset formatting, JSON parsing, and CSV writing.
- Passing tests means the local project structure is basically working.

## Step 5: Run A Small Topic Smoke Test

Run:

```powershell
python -m ai_engineering_starter_kit.main --count 3 --topic "learning Python for AI engineering"
```

Check that this file exists:

```text
outputs/llm_outputs.csv
```

Open the CSV. You should see columns:

```text
topic, summary, action_items
```

## Step 6: Run With Real Hugging Face Data

Run:

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 3
```

This loads real examples from the default Hugging Face dataset:

```text
stanfordnlp/imdb
```

Why this matters:

- Real data looks more credible in a portfolio.
- You learn how public datasets enter an AI workflow.
- You can talk about dataset source, fields, and limitations.

## Step 7: Run The Roadmap Deliverable

Run:

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 20
```

This creates the deliverable from Phase 0: 20 model outputs saved to CSV, using real public dataset inputs.

## Step 8: Inspect The Results Like An Engineer

Open the CSV and write down:

1. Did every row follow the schema?
2. Are the summaries useful?
3. Are the action items specific?
4. Did any outputs repeat too much?
5. What would you change in the prompt?

Add those notes to `docs/results_and_discussion.md`.

## Step 9: Read The Dataset Card

Open:

```text
DATASET_CARD.md
```

You should be able to explain:

- where the data came from
- which fields you used
- why the dataset is useful
- what the dataset does not prove

## Step 10: Prepare The GitHub Repo

Run:

```powershell
git init
git status
git add .
git commit -m "Create audience feedback insight pipeline"
```

Then create a GitHub repo and push it.

After pushing, confirm GitHub Actions passes. That is the CI part of the project.

## Step 11: Improve The README

Before calling the project done, make sure the README has:

- What the project does
- Setup commands
- How to add the API key
- How to run tests
- How to run the app
- Dataset source and dataset-card link
- Example output or screenshot
- What you learned
- What you would improve next
- Link to `docs/results_and_discussion.md`
- Link to `docs/recruiter_interview_prep.md`

## Step 12: Closeout Decision

You can close Project 1 when you can say:

I built a Python package that loads real Hugging Face dataset examples, calls an LLM API, asks for structured JSON, validates the response, saves 20 outputs to CSV, includes tests, and runs in GitHub Actions.

That is the first portfolio proof point from the roadmap.
