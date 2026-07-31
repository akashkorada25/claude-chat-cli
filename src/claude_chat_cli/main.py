import sys

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from claude_chat_cli.client import ChatClient
from claude_chat_cli.config import load_settings

console = Console()

HELP_TEXT = """
[bold]Commands[/bold]
  /help   Show this help
  /clear  Clear conversation history
  /quit   Exit the chat

Type a message and press Enter to chat with Claude.
"""


def print_welcome(model: str) -> None:
    console.print(
        Panel(
            f"[bold green]Claude Chat CLI[/bold green]\n"
            f"Model: [cyan]{model}[/cyan]\n\n"
            "Type [bold]/help[/bold] for commands.",
            border_style="green",
        )
    )


def stream_response(client: ChatClient, user_message: str) -> None:
    console.print()
    console.print("[bold magenta]Claude[/bold magenta] ", end="")

    try:
        for chunk in client.stream_reply(user_message):
            console.print(chunk, end="")
    except Exception as exc:
        console.print(f"\n[red]Error:[/red] {exc}")
        if client.history and client.history[-1]["role"] == "user":
            client.history.pop()
        return

    console.print("\n")


def handle_command(command: str, client: ChatClient) -> bool:
    if command in {"/quit", "/exit", "/q"}:
        console.print("[yellow]Goodbye![/yellow]")
        return False

    if command == "/clear":
        client.clear_history()
        console.print("[green]Conversation cleared.[/green]\n")
        return True

    if command == "/help":
        console.print(HELP_TEXT)
        return True

    console.print(f"[red]Unknown command:[/red] {command}\n")
    return True


def main() -> None:
    try:
        settings = load_settings()
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        sys.exit(1)

    client = ChatClient(settings)
    print_welcome(settings.model)

    while True:
        try:
            user_input = Prompt.ask("[bold green]›[/bold green]").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[yellow]Goodbye![/yellow]")
            break

        if not user_input:
            continue

        if user_input.startswith("/"):
            if not handle_command(user_input.lower(), client):
                break
            continue

        stream_response(client, user_input)


if __name__ == "__main__":
    main()
