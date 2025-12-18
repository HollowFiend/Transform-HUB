"""
CLI entrypoint for Transform-HUB.

Purpose:
- Provide commands like:
  - transform-hub hello
  - transform-hub list
  - transform-hub graph
  - transform-hub run <source> --to <target>
"""
import typer
from rich.console import Console

app = typer.Typer(no_args_is_help=True)
console = Console()

@app.command()
def hello():
    """Sanity check command."""
    console.print("[bold green]Transform-HUB is running.[/bold green]")

def main():
    app()
