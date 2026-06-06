from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str
    output_csv: str


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        api_key=os.getenv("OPENAI_API_KEY", ""),
        model=os.getenv("OPENAI_MODEL", "gpt-5-mini"),
        output_csv=os.getenv("OUTPUT_CSV", "outputs/llm_outputs.csv"),
    )

