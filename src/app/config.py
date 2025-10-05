"""Configuration management for the chatbot application."""

from pathlib import Path
from typing import Any, Dict


def load_config() -> Dict[str, Any]:
    """Load configuration from .env file and environment variables.

    Returns:
        Dict[str, Any]: Configuration dictionary

    """
    ...


def get_data_dir() -> Path:
    """Get the data directory path, create if not exists.

    Returns:
        Path: Path to data directory

    """
    ...
