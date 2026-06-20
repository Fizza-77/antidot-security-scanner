"""Detector for hardcoded HTTP URLs without TLS."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# Match hardcoded http:// URLs (exclude https://)
HTTP_URL_PATTERN = re.compile(
    r'(?<!["\'])http://[^\s"\'\)]+|["\']http://[^\s"\']+["\']',
    re.IGNORECASE,
)


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect hardcoded HTTP URLs that do not use TLS.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for HTTP-without-TLS anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []

    for line_num, line in enumerate(content.splitlines(), start=1):
        if HTTP_URL_PATTERN.search(line):
            findings.append(
                Finding(
                    file=file_path,
                    line=line_num,
                    vulnerability="HTTP without TLS: hardcoded http:// URL",
                    severity="Medium",
                    code=line.strip(),
                )
            )

    return findings
