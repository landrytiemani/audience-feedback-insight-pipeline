# Results And Discussion

Use this file after running the 20-row Hugging Face job.

## Business Use Case

This project simulates a first-pass feedback analysis workflow for a large technology company. A company like Netflix, Meta, Google, or Microsoft receives large amounts of text feedback from users, customers, viewers, or internal teams. Before a human team can decide what to fix or improve, the text needs to be summarized into clear business signals and possible next actions.

The starter project does not train a custom model. It builds the engineering workflow around an LLM: load real public text data, send each example to an LLM, request a fixed JSON structure, validate the output, and save the results for review.

## Results To Fill In

After running:

```powershell
python -m ai_engineering_starter_kit.main --source huggingface --count 20
```

Record:

- Output file: `outputs/llm_outputs.csv`
- Number of rows generated:
- Number of valid rows:
- Number of rows with useful summaries:
- Number of rows with weak or generic action items:

## Manual Review Notes

Inspect at least 5 rows from the CSV and write notes here.

| Row | What the model did well | What could be improved |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |

## Discussion

The project proves that an LLM can turn messy text into structured records that are easier to inspect. The biggest value is not only the model response. The value is the repeatable pipeline: data loading, prompt design, output validation, CSV storage, tests, and CI.

The main limitation is that JSON validation checks structure, not truth. A row can be valid JSON and still contain a weak summary. That is why manual review and future evaluation metrics are needed.

## Next Improvements

- Add a richer output schema with `sentiment`, `business_area`, and `urgency`.
- Compare model summaries against the original dataset labels.
- Add automatic quality checks for vague action items.
- Replace IMDb with a more direct customer-support, product-review, or app-review dataset.
- Build a small dashboard to inspect output quality.
