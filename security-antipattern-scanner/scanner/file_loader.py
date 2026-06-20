"""Recursive file loader for Python project scanning."""

from pathlib import Path

# Directory names to skip during recursive traversal
IGNORED_DIRS = {"venv", ".venv", "env", "__pycache__", ".git", "node_modules"}


def load_python_files(root: str | Path) -> list[tuple[str, str]]:
    """
    Recursively load all Python files from a project directory.

    Skips virtual environments and __pycache__ directories.
    Handles encoding errors safely by skipping unreadable files.

    Args:
        root: Path to the project root directory.

    Returns:
        List of (file_path, file_content) tuples.
    """
    root_path = Path(root)
    files: list[tuple[str, str]] = []

    if not root_path.exists():
        return files

    for path in root_path.rglob("*.py"):
        # Skip files inside ignored directories
        if any(part in IGNORED_DIRS for part in path.parts):
            continue

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            try:
                content = path.read_text(encoding="latin-1")
            except (UnicodeDecodeError, OSError):
                continue
        except OSError:
            continue

        files.append((str(path), content))

    return files
