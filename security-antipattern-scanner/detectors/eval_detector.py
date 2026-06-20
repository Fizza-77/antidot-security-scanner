"""Detector for eval() and exec() usage."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# Match eval(...) or exec(...) calls (word boundary to avoid false positives)
EVAL_EXEC_PATTERN = re.compile(
    r"\b(eval|exec)\s*\(",
    re.IGNORECASE,
)


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect eval() and exec() usage in Python source code.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for eval/exec anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []

    for line_num, line in enumerate(content.splitlines(), start=1):
        match = EVAL_EXEC_PATTERN.search(line)
        if match:
            func_name = match.group(1).lower()
            findings.append(
                Finding(
                    file=file_path,
                    line=line_num,
                    vulnerability=f"Eval Injection: {func_name}() usage",
                    severity="Critical",
                    code=line.strip(),
                )
            )

    return findings
