from collections.abc import Iterator

from anthropic import Anthropic

from claude_chat_cli.config import Settings


class ChatClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._client = Anthropic(api_key=settings.api_key)
        self._history: list[dict[str, str]] = []

    @property
    def history(self) -> list[dict[str, str]]:
        return self._history

    def clear_history(self) -> None:
        self._history.clear()

    def stream_reply(self, user_message: str) -> Iterator[str]:
        self._history.append({"role": "user", "content": user_message})

        with self._client.messages.stream(
            model=self._settings.model,
            max_tokens=self._settings.max_tokens,
            messages=self._history,
        ) as stream:
            chunks: list[str] = []
            for text in stream.text_stream:
                chunks.append(text)
                yield text

        assistant_message = "".join(chunks)
        self._history.append({"role": "assistant", "content": assistant_message})
