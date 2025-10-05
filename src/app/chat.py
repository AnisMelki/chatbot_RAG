"""Chat module for generating responses."""

from typing import Dict, List

from .vector_index import VectorIndex


def answer(
    query: str, vector_index: VectorIndex, chat_history: List[Dict[str, str]] = None
) -> str:
    """Generate response to user query.

    Args:
        query: User question
        vector_index: Vector index for retrieval
        chat_history: Optional chat history

    Returns:
        str: Generated response

    """
    ...
