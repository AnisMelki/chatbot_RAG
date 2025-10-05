"""Text splitting module."""

from typing import List

from langchain.text_splitter import TextSplitter


def create_splitter(chunk_size: int, chunk_overlap: int) -> TextSplitter:
    """Create a text splitter with given parameters.

    Args:
        chunk_size: Maximum size of each chunk
        chunk_overlap: Number of characters to overlap between chunks

    Returns:
        TextSplitter: Configured text splitter

    """
    ...


def split_text(text: str, splitter: TextSplitter) -> List[str]:
    """Split text into chunks using the provided splitter.

    Args:
        text: Text to split
        splitter: TextSplitter instance to use

    Returns:
        List[str]: List of text chunks

    """
    ...
