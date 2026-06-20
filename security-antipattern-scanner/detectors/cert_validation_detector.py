"""Detector for disabled SSL/TLS certificate validation."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# Patterns indicating disabled certificate validation
CERT_PATTERNS = [
    (re.compile(r"verify\s*=\s*False"), "verify=False"),
    (re.compile(r"ssl\.CERT_NONE"), "ssl.CERT_NONE"),
    (re.compile(r"check_hostname\s*=\s*False"), "check_hostname=False"),
    (re.compile(r"ssl\._create_unverified_context\s*\("), "unverified SSL context"),
    (re.compile(r"urllib3\.disable_warnings"), "disabled SSL verification warnings"),
    (re.compile(r"requests\.packages\.urllib3\.disable_warnings"), "disabled SSL verification warnings"),
    (re.compile(r"CERT_NONE"), "ssl.CERT_NONE"),
]


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect disabled SSL/TLS certificate validation.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for certificate validation anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []
    seen_lines: set[int] = set()

    for line_num, line in enumerate(content.splitlines(), start=1):
        if line_num in seen_lines:
            continue

        for pattern, label in CERT_PATTERNS:
            if pattern.search(line):
                findings.append(
                    Finding(
                        file=file_path,
                        line=line_num,
                        vulnerability=f"No Certificate Validation: {label}",
                        severity="High",
                        code=line.strip(),
                    )
                )
                seen_lines.add(line_num)
                break

    return findings
