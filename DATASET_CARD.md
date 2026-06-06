# Dataset Card

## Dataset

Default dataset: `stanfordnlp/imdb`

Source: Hugging Face Hub

Intended starter use: real text inputs for LLM summarization, business-signal extraction, structured JSON extraction, and manual quality review.

## Why This Dataset

The IMDb dataset is a recognizable benchmark-style sentiment dataset. It is useful for a beginner project because each row has real review text and a label, but the project does not require model training yet.

In this project, the dataset is used as input data for LLM calls. The app asks the LLM to return structured JSON for each real example, then saves the result to CSV for inspection.

Business interpretation: this is a beginner-safe stand-in for customer or audience feedback analysis. For a company like Netflix, movie-review text is close to the type of audience signal teams may inspect when evaluating content experience, satisfaction, and possible product or recommendation issues.

## Fields Used

- `text`: review text sent to the LLM
- `label`: original sentiment label included as context

## Data Handling

- The app streams examples from Hugging Face instead of downloading the whole dataset.
- Each text example is trimmed before being sent to the LLM.
- Generated outputs are saved locally to `outputs/llm_outputs.csv`.
- Do not upload private API keys, `.env`, or sensitive local outputs.

## Limitations

- IMDb reviews are useful for a starter project, but they are not a business production dataset.
- The original labels are simple sentiment labels, not complete ground truth for summarization quality.
- Manual review is still required. A valid JSON response is not automatically a high-quality response.

## Next Dataset Upgrade

After closing this first project, upgrade to a dataset closer to the AI engineer role you want:

- customer support tickets
- product reviews
- help center questions
- legal or policy documents
- medical or financial text only if you understand the privacy and compliance constraints
