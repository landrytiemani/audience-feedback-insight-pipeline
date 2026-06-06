from dataclasses import dataclass


PROMPT_TEMPLATE = """
You are a data scientist analyzing customer or audience feedback for a large technology company.

Return only valid JSON with these exact fields:
- topic: string
- summary: string
- action_items: array of 3 short strings

The summary should explain the main business signal in plain English.
The action_items should be practical next steps a product, content, or operations team could take.

Feedback input:
{topic}
""".strip()


@dataclass
class LLMClient:
    api_key: str
    model: str

    def generate_structured_text(self, topic: str) -> str:
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY is missing. Add it to your .env file.")

        from openai import OpenAI

        client = OpenAI(api_key=self.api_key)
        response = client.responses.create(
            model=self.model,
            input=PROMPT_TEMPLATE.format(topic=topic),
        )
        return response.output_text
