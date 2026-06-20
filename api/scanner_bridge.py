"""Bridge to the existing security-antipattern-scanner package."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

# Add scanner project to Python path (detectors + scanner modules)
SCANNER_ROOT = Path(__file__).resolve().parent.parent / "security-antipattern-scanner"
if str(SCANNER_ROOT) not in sys.path:
    sys.path.insert(0, str(SCANNER_ROOT))

from scanner.file_loader import IGNORED_DIRS, load_python_files  # noqa: E402
from scanner.scan_engine import count_by_severity, run_scan  # noqa: E402


def normalize_path(path: str) -> str:
    """Normalize paths for comparison."""
    if not path:
        return ""
    try:
        return str(Path(path).resolve()).lower()
    except OSError:
        return str(Path(path)).lower()


def to_relative_path(file_path: str, project_root: Path) -> str:
    """Convert absolute file path to project-relative POSIX path."""
    try:
        return Path(file_path).relative_to(project_root).as_posix()
    except ValueError:
        return Path(file_path).name


def rel_findings(findings: list[dict[str, Any]], project_root: Path) -> list[dict[str, Any]]:
    """Return findings with file paths relative to project root."""
    rel: list[dict[str, Any]] = []
    for item in findings:
        entry = dict(item)
        entry["file"] = to_relative_path(item.get("file", ""), project_root)
        rel.append(entry)
    return rel


def list_project_files(project_root: Path, findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Build file list with vulnerability counts for the explorer."""
    counts: dict[str, int] = {}
    for finding in findings:
        fp = finding.get("file", "")
        counts[fp] = counts.get(fp, 0) + 1

    files: list[dict[str, Any]] = []
    root = Path(project_root)

    for py_path in sorted(root.rglob("*.py")):
        if any(part in IGNORED_DIRS for part in py_path.parts):
            continue
        rel = to_relative_path(str(py_path), root)
        count = counts.get(rel, 0)
        files.append(
            {
                "id": rel,
                "name": py_path.name,
                "path": rel,
                "count": count,
                "hasVuln": count > 0,
            }
        )
    return files


def build_summary(findings: list[dict[str, Any]]) -> dict[str, int]:
    """Aggregate severity counts for dashboard."""
    counts = count_by_severity(findings)
    return {
        "critical": counts.get("Critical", 0),
        "high": counts.get("High", 0),
        "medium": counts.get("Medium", 0),
        "low": counts.get("Low", 0),
        "total": len(findings),
    }


def compute_security_score(findings: list[dict[str, Any]]) -> int:
    """Compute 0–100 security score from findings."""
    if not findings:
        return 100
    weights = {"Critical": 15, "High": 8, "Medium": 4, "Low": 2}
    penalty = sum(weights.get(f.get("severity", "Low"), 2) for f in findings)
    return max(0, min(100, 100 - penalty))


def run_project_scan(project_root: Path) -> list[dict[str, Any]]:
    """Execute the existing scan engine and return relative-path findings."""
    raw = run_scan(project_root)
    return rel_findings(raw, project_root)


def read_file_content(file_path: Path) -> str:
    """Read source file with encoding fallback."""
    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        try:
            return file_path.read_text(encoding="latin-1")
        except OSError:
            return ""
    except OSError:
        return ""


def resolve_file_path(project_root: Path, rel_path: str) -> Path | None:
    """Resolve a relative file path safely inside project root."""
    root = project_root.resolve()
    candidate = (root / rel_path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return None
    if not candidate.is_file():
        return None
    return candidate
