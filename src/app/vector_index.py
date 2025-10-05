"""Vector index for efficient similarity search."""

from pathlib import Path
from typing import Any, Dict, List

from .embeddings import EmbeddingModel
from .store import VectorStore


class VectorIndex:
    """Main vector index combining embeddings and storage."""

    def __init__(
        self,
        embedding_model: EmbeddingModel,
        vector_store: VectorStore,
        index_path: Path,
    ):
        """Initialize vector index.

        Args:
            embedding_model: Model for creating embeddings
            vector_store: Store for vector similarity search
            index_path: Path to index storage

        """
        ...

    def add_texts(self, texts: List[str], metadata: List[Dict[str, Any]]) -> None:
        """Add texts and metadata to the index.

        Args:
            texts: List of text chunks
            metadata: List of metadata for each chunk

        """
        ...

    def search(self, query: str, k: int = 4) -> List[Dict[str, Any]]:
        """Search for similar texts.

        Args:
            query: Search query
            k: Number of results to return

        Returns:
            List[Dict[str, Any]]: Search results with metadata

        """
        ...
