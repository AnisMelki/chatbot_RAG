"""Vector store interface and implementations."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List


class VectorStore(ABC):
    """Abstract base class for vector stores."""

    @abstractmethod
    def add(
        self, embeddings: List[List[float]], metadata: List[Dict[str, Any]]
    ) -> None:
        """Add vectors and metadata to the store.

        Args:
            embeddings: List of embedding vectors
            metadata: List of metadata dictionaries

        """
        pass

    @abstractmethod
    def search(self, query_vector: List[float], k: int) -> List[Dict[str, Any]]:
        """Search for similar vectors.

        Args:
            query_vector: Query embedding vector
            k: Number of results to return

        Returns:
            List[Dict[str, Any]]: List of search results with metadata

        """
        pass
