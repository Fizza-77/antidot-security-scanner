"""Path normalization helpers for consistent file matching."""

from pathlib import Path


def normalize_path(path: str) -> str:
    """Normalize a file path for reliable cross-platform comparison."""
    if not path:
        return ""
    try:
        return str(Path(path).resolve()).lower()
    except OSError:
        return str(Path(path)).lower()
