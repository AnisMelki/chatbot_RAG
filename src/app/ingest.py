"""Document ingestion module."""

from pathlib import Path


def ingest_pdf(file_path: Path) -> str:
    """Ingest a PDF file and extract its text content.

    Args:
        file_path: Path to the PDF file

    Returns:
        str: Extracted text content

    """
    ...


def ingest_txt(file_path: Path) -> str:
    """Ingest a text file and return its content.

    Args:
        file_path: Path to the text file

    Returns:
        str: File content

    """
    ...
