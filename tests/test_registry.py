"""Tests for the IndexRegistry implementation.

These tests exercise load/save, corrupted file handling,
needs_upsert, and persistence via mark_indexed. They use pytest's
tmp_path fixture and perform only local file I/O.
"""

import json
from pathlib import Path

from app.registry import IndexRegistry


def test_load_save_simple(tmp_path: Path) -> None:
    """Saving and loading a simple entry persists as JSON."""
    registry_path = tmp_path / "registry.json"
    reg = IndexRegistry(registry_path)

    # initially empty
    assert isinstance(reg.load(), dict)
    assert reg.load().get("chunks") == {}

    # mark an entry and ensure it's persisted and loadable by a new instance
    reg.mark_indexed("chunk-1", "hashA", "v1")
    reg2 = IndexRegistry(registry_path)
    data = reg2.load()
    assert "chunk-1" in data.get("chunks", {})
    assert data["chunks"]["chunk-1"]["chunk_hash"] == "hashA"
    assert data["chunks"]["chunk-1"]["embed_version"] == "v1"


def test_load_corrupted_file_returns_empty(tmp_path: Path) -> None:
    """A corrupted registry file results in an empty registry dict."""
    registry_path = tmp_path / "registry.json"
    # write invalid JSON
    registry_path.write_text("not a json", encoding="utf-8")

    reg = IndexRegistry(registry_path)
    loaded = reg.load()
    # should gracefully return empty structure
    assert isinstance(loaded, dict)
    assert loaded.get("chunks") == {}


def test_needs_upsert_true_false(tmp_path: Path) -> None:
    """needs_upsert returns True for new/mismatched hash/version."""
    registry_path = tmp_path / "registry.json"
    reg = IndexRegistry(registry_path)

    # new chunk needs upsert
    assert reg.needs_upsert("c1", "h1", "v1") is True

    # mark indexed
    reg.mark_indexed("c1", "h1", "v1")
    # same values -> no upsert
    assert reg.needs_upsert("c1", "h1", "v1") is False

    # different hash -> needs upsert
    assert reg.needs_upsert("c1", "h2", "v1") is True

    # different version -> needs upsert
    assert reg.needs_upsert("c1", "h1", "v2") is True


def test_mark_indexed_persists(tmp_path: Path) -> None:
    """mark_indexed writes the expected JSON structure to disk."""
    registry_path = tmp_path / "registry.json"
    reg = IndexRegistry(registry_path)

    reg.mark_indexed("chunk-x", "hashX", "ver42")

    # Read file directly and validate JSON content
    raw = json.loads(registry_path.read_text(encoding="utf-8"))
    assert "chunks" in raw
    assert raw["chunks"]["chunk-x"]["chunk_hash"] == "hashX"
    assert raw["chunks"]["chunk-x"]["embed_version"] == "ver42"
