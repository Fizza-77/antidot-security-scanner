"""Hierarchical project file tree for the explorer panel."""

from pathlib import Path
from typing import Any

from scanner.file_loader import IGNORED_DIRS
from ui.paths import normalize_path


def _should_skip(path: Path) -> bool:
    """Return True if path is inside an ignored directory."""
    return any(part in IGNORED_DIRS for part in path.parts)


def _finding_count_for_file(counts: dict[str, int], py_path: Path) -> int:
    """Look up finding count using normalized path keys."""
    resolved = normalize_path(str(py_path))
    return counts.get(resolved, 0)


def build_file_tree(
    project_root: Path,
    findings: list[dict[str, Any]],
) -> dict[str, Any]:
    """
    Build a nested tree of Python files with finding counts.

    Returns a dict keyed by folder/file names. Directories contain a
    '__dirs__' sub-dict and '__files__' list.
    """
    counts: dict[str, int] = {}
    for finding in findings:
        file_path = finding.get("file", "")
        norm = normalize_path(file_path)
        counts[norm] = counts.get(norm, 0) + 1

    tree: dict[str, Any] = {"__dirs__": {}, "__files__": []}

    if not project_root.exists():
        return tree

    py_files = sorted(
        p for p in project_root.rglob("*.py") if not _should_skip(p)
    )

    for py_path in py_files:
        rel = py_path.relative_to(project_root)
        parts = rel.parts
        node = tree

        for folder in parts[:-1]:
            if folder not in node["__dirs__"]:
                node["__dirs__"][folder] = {"__dirs__": {}, "__files__": []}
            node = node["__dirs__"][folder]

        node["__files__"].append(
            {
                "name": parts[-1],
                "path": str(py_path.resolve()),
                "rel_path": str(rel),
                "count": _finding_count_for_file(counts, py_path),
            }
        )

    return tree


def list_all_files(tree: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten a file tree into a list of file entries."""
    files: list[dict[str, Any]] = []
    files.extend(tree.get("__files__", []))

    for subdir in tree.get("__dirs__", {}).values():
        files.extend(list_all_files(subdir))

    return files


def file_indicator(count: int) -> str:
    """Return red or green indicator based on finding count."""
    return "🔴" if count > 0 else "🟢"
