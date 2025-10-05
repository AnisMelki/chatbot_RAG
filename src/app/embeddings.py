"""Lightweight test-friendly embedding model.

Provides a deterministic, local EmbeddingModel implementation that
produces fixed-size vectors using numpy. The class makes no network
calls so tests can instantiate or mock it without side effects.
"""

from __future__ import annotations

import hashlib
from typing import List, Optional

import numpy as np


class EmbeddingModel:
    """Deterministic, local embedding model.

    Args:
        model_name: human-readable name (affects deterministic outputs)
        version: numeric version that affects outputs
        normalize: default behavior for encode() when normalize is None

    """

    def __init__(self, model_name: str, version: int, normalize: bool = True) -> None:
        """Create a new EmbeddingModel instance.

        This constructor is lightweight and deterministic; it does not
        download or initialize external models.
        """
        self._model_name = str(model_name)
        self._version = int(version)
        self._normalize_default = bool(normalize)
        # internal defaults
        self._dimension = 768
        self._batch_size = 64

    @property
    def name(self) -> str:
        """Model name provided at construction."""
        return self._model_name

    @property
    def version(self) -> int:
        """Model version provided at construction."""
        return self._version

    def _seed_for_text(self, text: str) -> int:
        # Compute a small deterministic seed from model_name, version, text
        s = f"{self._model_name}:{self._version}:{text}".encode("utf-8")
        h = hashlib.sha256(s).digest()
        return int.from_bytes(h[:4], "big")

    def _embed_one(self, text: str) -> np.ndarray:
        # Deterministic RNG-based embedding
        seed = self._seed_for_text(text)
        rng = np.random.default_rng(seed)
        return rng.standard_normal(self._dimension, dtype=np.float32)

    def encode(
        self,
        texts: List[str],
        normalize: Optional[bool] = None,
    ) -> List[List[float]]:
        """Encode a list of texts into vectors.

        Args:
            texts: list of strings to embed
            normalize: whether to L2-normalize the returned vectors. If
                None, the instance default is used.

        Returns:
            List of embedding vectors as Python nested lists (float)

        """
        if normalize is None:
            normalize = self._normalize_default

        out: List[List[float]] = []
        n = len(texts)
        if n == 0:
            return out

        for i in range(0, n, self._batch_size):
            batch = texts[i : i + self._batch_size]
            arr = np.empty((len(batch), self._dimension), dtype=np.float32)
            for j, txt in enumerate(batch):
                arr[j] = self._embed_one(txt)

            if normalize:
                norms = np.linalg.norm(arr, axis=1, keepdims=True)
                norms[norms == 0.0] = 1.0
                arr = arr / norms

            out.extend(arr.tolist())

        return out


def embed_texts(
    texts: List[str],
    model_name: str = "local",
    version: int = 1,
    normalize: bool = True,
) -> List[List[float]]:
    """Return embeddings for texts using a short-lived model."""
    model = EmbeddingModel(model_name=model_name, version=version, normalize=normalize)
    return model.encode(texts)


__all__ = ["EmbeddingModel", "embed_texts"]
