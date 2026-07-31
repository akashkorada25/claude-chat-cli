import os
from dataclasses import dataclass

from dotenv import load_dotenv

DEFAULT_MODEL = "claude-sonnet-4-20250514"
DEFAULT_MAX_TOKENS = 4096


@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str
    max_tokens: int


def load_settings() -> Settings:
    load_dotenv()

    api_key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    return Settings(
        api_key=api_key,
        model=os.getenv("CLAUDE_MODEL", DEFAULT_MODEL).strip(),
        max_tokens=int(os.getenv("CLAUDE_MAX_TOKENS", str(DEFAULT_MAX_TOKENS))),
    )
