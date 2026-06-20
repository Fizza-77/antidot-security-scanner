"""Central scan engine that orchestrates file loading and detection."""

from pathlib import Path
from typing import Any

from detectors import ALL_DETECTORS
from scanner.file_loader import load_python_files
from scanner.result_model import Finding


def run_scan(project_root: str | Path) -> list[dict[str, Any]]:
    """
    Run a full security scan on a Python project.

    Loads all Python files, runs every detector, and aggregates findings.

    Args:
        project_root: Path to the root of the project to scan.

    Returns:
        List of finding dictionaries with keys:
        file, line, vulnerability, severity, code.
    """
    files = load_python_files(project_root)
    all_findings: list[Finding] = []

    for file_path, content in files:
        for detector in ALL_DETECTORS:
            findings = detector(file_path, content)
            all_findings.extend(findings)

    return [finding.to_dict() for finding in all_findings]


def count_by_severity(findings: list[dict[str, Any]]) -> dict[str, int]:
    """Count findings grouped by severity level."""
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for finding in findings:
        severity = finding.get("severity", "Low")
        counts[severity] = counts.get(severity, 0) + 1
    return counts
