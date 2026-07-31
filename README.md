# Claude Chat CLI

A simple terminal chat app powered by [Anthropic Claude](https://docs.anthropic.com/).

## Features

- Stream Claude responses in real time
- Multi-turn conversation with history
- Markdown rendering in the terminal
- Commands: `/help`, `/clear`, `/quit`

## Setup

1. **Create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. **Install the project**

```bash
pip install -e .
```

3. **Configure your API key**

```bash
cp .env.example .env
```

Edit `.env` and set your Anthropic API key:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Optional environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `CLAUDE_MODEL` | `claude-sonnet-4-20250514` | Model to use |
| `CLAUDE_MAX_TOKENS` | `4096` | Max tokens per response |

## Usage

```bash
claude-chat
```

Or run directly:

```bash
python -m claude_chat_cli.main
```

## Project structure

```
claude-chat-cli/
├── src/claude_chat_cli/
│   ├── client.py    # Anthropic API client with streaming
│   ├── config.py    # Environment / settings
│   └── main.py      # CLI entry point
├── .env.example
├── pyproject.toml
└── README.md
```

## Requirements

- Python 3.10+
- Anthropic API key
