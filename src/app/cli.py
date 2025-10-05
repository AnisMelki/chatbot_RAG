"""CLI interface using Typer."""

from pathlib import Path

import typer

app = typer.Typer()


@app.command()
def ingest(
    file_path: Path = typer.Argument(..., help="Path to document to ingest"),
    index_name: str = typer.Option("default", help="Name of the index"),
) -> None:
    """Ingest a document into the vector store."""
    ...


@app.command()
def query(
    question: str = typer.Argument(..., help="Question to ask"),
    index_name: str = typer.Option("default", help="Name of the index"),
    k: int = typer.Option(4, help="Number of chunks to retrieve"),
) -> None:
    """Query the knowledge base."""
    ...


def main() -> None:
    """CLI entry point."""
    app()
