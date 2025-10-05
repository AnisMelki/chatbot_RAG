"""Pytest configuration for test environment.

This ensures the repository `src` directory is on sys.path so tests can
import the `app` package with normal imports while keeping test modules
lint-friendly (no runtime imports before top-level imports).
"""

import os
import sys


def pytest_configure() -> None:
    """Ensure the project's `src` dir is present on sys.path for tests."""
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    src = os.path.join(root, "src")
    if src not in sys.path:
        sys.path.insert(0, src)
