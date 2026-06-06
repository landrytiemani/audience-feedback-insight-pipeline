# Project Checklist

Use this as your closeout checklist. Do not mark the project complete until every required item is done.

## Required

- [ ] Create and activate a virtual environment.
- [ ] Install the package with `python -m pip install -e ".[dev]"`.
- [ ] Create `.env` from `.env.example`.
- [ ] Add `OPENAI_API_KEY` to `.env`.
- [ ] Run `pytest` successfully.
- [ ] Run the app with `--count 3` as a simple smoke test.
- [ ] Run the app with Hugging Face data: `python -m ai_engineering_starter_kit.main --source huggingface --count 3`.
- [ ] Run the app with `--source huggingface --count 20` for the roadmap deliverable.
- [ ] Confirm `outputs/llm_outputs.csv` has 20 rows plus the header.
- [ ] Read the CSV and manually inspect at least 5 rows.
- [ ] Read `DATASET_CARD.md` and understand why this dataset was used.
- [ ] Fill in `docs/results_and_discussion.md`.
- [ ] Write 3 notes about output problems or improvements.
- [ ] Read `docs/recruiter_interview_prep.md` and answer the questions out loud.
- [ ] Initialize Git.
- [ ] Commit the project.
- [ ] Push it to GitHub.
- [ ] Confirm GitHub Actions passes.
- [ ] Add a screenshot or short GIF of the app running.

## Beginner Explanation You Should Be Able To Give

- [ ] What a virtual environment is.
- [ ] Why `.env` is not committed.
- [ ] What the LLM API client does.
- [ ] What JSON validation means.
- [ ] Why saving to CSV helps inspection.
- [ ] Why real dataset inputs give the project more credibility.
- [ ] What tests protect.
- [ ] What CI does on GitHub.

## Done Definition

The project is done when another person can clone the repo, follow the README, run the tests, run the script against real Hugging Face data, and understand the output.
