"""Tests for EmbeddingModel using monkeypatch to avoid any real model.

These tests patch the low-level embedding generator so no network or
heavy computation is performed. They verify the returned shape and the
optional L2-normalization behavior.
"""

import numpy as np

from app.embeddings import EmbeddingModel


def test_encode_shape_and_type(monkeypatch):
    """Encode should return a list of lists with the expected shape and types.

    We monkeypatch the instance's _embed_one to return a small fixed numpy
    vector and set the model's internal dimension to match, so the test is
    fast and deterministic.
    """
    model = EmbeddingModel("test", 1, normalize=False)
    # Use a very small dimension for the test
    model._dimension = 3

    def fake_embed_one(text: str) -> np.ndarray:
        return np.array([1.0, 2.0, 3.0], dtype=np.float32)

    monkeypatch.setattr(model, "_embed_one", fake_embed_one)

    texts = ["a", "b"]
    out = model.encode(texts, normalize=False)

    assert isinstance(out, list)
    assert len(out) == len(texts)
    for vec in out:
        assert isinstance(vec, list)
        assert len(vec) == 3
        assert all(isinstance(x, float) for x in vec)


def test_normalization_applied_and_skipped(monkeypatch):
    """When normalize=True vectors are L2-normalized; when False they are raw."""
    model = EmbeddingModel("test", 2, normalize=False)
    model._dimension = 3

    # Return a vector with norm 5 (3-4-0 triangle)
    def fake_embed_one(text: str) -> np.ndarray:
        return np.array([3.0, 4.0, 0.0], dtype=np.float32)

    monkeypatch.setattr(model, "_embed_one", fake_embed_one)

    raw = model.encode(["x"], normalize=False)
    raw_v = np.asarray(raw[0], dtype=np.float32)
    assert np.isclose(np.linalg.norm(raw_v), 5.0)

    normed = model.encode(["x"], normalize=True)
    n_v = np.asarray(normed[0], dtype=np.float32)
    assert np.isclose(np.linalg.norm(n_v), 1.0)
