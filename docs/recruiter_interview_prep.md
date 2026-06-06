# Recruiter Interview Prep

## Project Pitch

I built a Python LLM pipeline that loads real public text data, asks an LLM to extract structured business insights, validates the JSON response, and saves the results to CSV. The project demonstrates the core data science and AI engineering workflow behind customer-feedback analysis at large technology companies.

## Explain It Like I Am 10

Imagine a company gets thousands of messages from users. Reading them one by one is slow. This project takes each message, asks an AI helper to summarize the important point, checks that the answer is shaped correctly, and puts the answer into a spreadsheet-like file so people can review it.

The important part is not only asking AI a question. The important part is building a clean machine around the AI so the work can be repeated, tested, and shared.

## Terms You Must Know

- LLM: a large language model, which is an AI system that can read and write text.
- API: a way for one program to ask another service to do something.
- Prompt: the instruction sent to the LLM.
- JSON: a strict text format for structured data.
- Schema: the expected shape of the JSON output.
- Validation: checking that the output follows the expected shape.
- CSV: a simple table file that can be opened in Excel, Sheets, or Python.
- Hugging Face dataset: a public dataset hosted on Hugging Face.
- CI: automated checks that run on GitHub when code is pushed.

## Why This Strategy

This project starts with an LLM pipeline instead of model training because the first roadmap milestone is about engineering fundamentals. Recruiters need to see that I can structure a project, use real data, handle secrets safely, validate outputs, write tests, and explain limitations.

The dataset is public and reproducible, so another person can run the same workflow. The output is saved to CSV because CSV is easy to inspect, easy to share, and easy to use for later analysis.

## Questions Recruiters May Ask

1. What business problem does this solve?

It helps teams process large volumes of text feedback into summaries and recommended actions.

2. Why did you use an LLM instead of training a model?

This first project focuses on building a reliable AI workflow. Training is a later step. Here, the goal is prompt design, structured output, validation, and reproducibility.

3. Why do you validate JSON?

Because downstream systems need predictable fields. If the model returns messy text, the pipeline can fail or produce unusable data.

4. What are the limitations?

The model can produce valid but low-quality answers. The dataset is a starter dataset, not a production customer dataset. Manual review and better evaluation are still needed.

5. How would you improve it?

I would add sentiment, urgency, and business category fields, then compare the model output with labels or human review notes. I would also test a more direct customer-support or product-review dataset.

6. What does this show about you as a data scientist?

It shows that I can connect data, model calls, validation, outputs, tests, and documentation into a reproducible workflow.
