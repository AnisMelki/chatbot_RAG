"""Registry for managing document and chunk indices.

This module provides a small on-disk registry that tracks indexed
chunks and their embedding versions. It intentionally keeps the
implementation dependency-free (stdlib only), uses explicit types, and
performs atomic writes when persisting state.
"""

from __future__ import annotations

import json
import logging
import os
import tempfile
from pathlib import Path
from typing import Any, Dict

_LOGGER = logging.getLogger(__name__)


class IndexRegistry:
    """Simple file-backed registry for indexed chunks.

    The registry stores JSON with at least the top-level key ``chunks``
    which maps chunk_id -> {"chunk_hash": str, "embed_version": str}.

    All file operations are UTF-8 and saves are atomic (write to a temp
    file then replace).
    """

    def __init__(self, path: Path) -> None:
        """Create a registry bound to ``path``.

        Args:
            path: Path to the registry JSON file. The parent directory is
                created if it does not exist.

        """
        self._path: Path = Path(path)
        parent = self._path.parent
        parent.mkdir(parents=True, exist_ok=True)
        self._data: Dict[str, Any] = self.load()

    def load(self) -> Dict[str, Any]:
        """Load and return registry data from disk.

        Returns an empty dict if the file does not exist or is
        unreadable/corrupt. Any errors are logged.
        """
        if not self._path.exists():
            _LOGGER.debug("Registry file %s does not exist, starting empty", self._path)
            return {"chunks": {}}

        try:
            with self._path.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
            # Ensure expected structure
            if not isinstance(data, dict):
                _LOGGER.warning(
                    "Registry file %s does not contain a JSON object", self._path
                )
                return {"chunks": {}}
            data.setdefault("chunks", {})
            return data
        except Exception as exc:  # pragma: no cover - defensive logging
            _LOGGER.warning("Failed to load registry %s: %s", self._path, exc)
            return {"chunks": {}}

    def save(self) -> None:
        """Persist the registry to disk using an atomic replace.

        The file is written to a temporary file in the same directory and
        then moved into place with ``os.replace`` to ensure atomicity on
        most platforms.
        """
        parent = self._path.parent
        parent.mkdir(parents=True, exist_ok=True)

        fd = None
        tmp_path = None
        try:
            # Create a named temporary file in the same directory. Use
            # delete=False so we can replace it on Windows.
            fd, tmp_path = tempfile.mkstemp(prefix=".tmp-registry-", dir=str(parent))
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(self._data, fh, ensure_ascii=False, indent=2)
                fh.flush()
                os.fsync(fh.fileno())
            # Atomic replace
            os.replace(tmp_path, str(self._path))
            _LOGGER.debug("Registry saved to %s", self._path)
        except Exception as exc:  # pragma: no cover - disk errors
            _LOGGER.error("Failed to save registry to %s: %s", self._path, exc)
            # Clean up the temp file if it exists
            try:
                if tmp_path and os.path.exists(tmp_path):
                    os.remove(tmp_path)
            except Exception:
                pass

    def needs_upsert(self, chunk_id: str, chunk_hash: str, embed_version: str) -> bool:
        """Return True if the chunk should be (re)upserted into the index.

        A chunk needs upsert when it does not exist in the registry or
        when either the stored hash or the embedding version differs from
        the provided values.
        """
        chunks: Dict[str, Any] = self._data.get("chunks", {})
        existing = chunks.get(chunk_id)
        if existing is None:
            return True
        # Compare stored values (tolerant to missing keys)
        stored_hash = existing.get("chunk_hash")
        stored_version = existing.get("embed_version")
        if stored_hash != chunk_hash or stored_version != embed_version:
            return True
        return False

    def mark_indexed(self, chunk_id: str, chunk_hash: str, embed_version: str) -> None:
        """Record that a chunk has been indexed and persist the registry.

        This updates the in-memory registry and performs a save.
        """
        self._data.setdefault("chunks", {})
        self._data["chunks"][chunk_id] = {
            "chunk_hash": chunk_hash,
            "embed_version": embed_version,
        }
        self.save()
