"""Detector for debug mode enabled in deployment configurations."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# Match debug=True or DEBUG=True (common in Flask, Django, etc.)
DEBUG_PATTERN = re.compile(
    r"\b(DEBUG|debug)\s*=\s*True\b",
)


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect debug=True or DEBUG=True in configuration.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for debug-mode anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []

    for line_num, line in enumerate(content.splitlines(), start=1):
        if DEBUG_PATTERN.search(line):
            findings.append(
                Finding(
                    file=file_path,
                    line=line_num,
                    vulnerability="Deployment with Debug=True",
                    severity="Medium",
                    code=line.strip(),
                )
            )

    return findings
