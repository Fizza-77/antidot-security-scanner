"""Detector for SQL injection via unsafe query construction."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# SQL keywords that indicate a query string
SQL_KEYWORDS = re.compile(
    r"\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|WHERE|FROM|INTO)\b",
    re.IGNORECASE,
)

# Unsafe SQL construction patterns
SQL_CONCAT_PATTERN = re.compile(
    r'["\'].*\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b.*["\']\s*\+',
    re.IGNORECASE,
)

SQL_FSTRING_PATTERN = re.compile(
    r'f["\'].*\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b',
    re.IGNORECASE,
)

SQL_PERCENT_PATTERN = re.compile(
    r'["\'].*\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b.*["\']\s*%',
    re.IGNORECASE,
)

SQL_FORMAT_PATTERN = re.compile(
    r'["\'].*\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b.*["\']\.format\s*\(',
    re.IGNORECASE,
)

# Broader patterns for variable concatenation in SQL context
SQL_VAR_CONCAT = re.compile(
    r'(query|sql|stmt|statement)\s*=\s*["\'].*["\']\s*\+',
    re.IGNORECASE,
)

SQL_VAR_FSTRING = re.compile(
    r'(query|sql|stmt|statement)\s*=\s*f["\']',
    re.IGNORECASE,
)


def _is_sql_line(line: str) -> bool:
    """Check if a line appears to involve SQL query construction."""
    return bool(SQL_KEYWORDS.search(line))


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect SQL injection via unsafe string construction.

    Detects concatenation, f-strings, % formatting, and .format() in SQL queries.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for SQL injection anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []
    seen_lines: set[int] = set()

    patterns = [
        (SQL_CONCAT_PATTERN, "SQL Injection: query string concatenation"),
        (SQL_FSTRING_PATTERN, "SQL Injection: f-string SQL query"),
        (SQL_PERCENT_PATTERN, "SQL Injection: % formatting in SQL"),
        (SQL_FORMAT_PATTERN, "SQL Injection: .format() SQL construction"),
        (SQL_VAR_CONCAT, "SQL Injection: query string concatenation"),
        (SQL_VAR_FSTRING, "SQL Injection: f-string SQL query"),
    ]

    for line_num, line in enumerate(content.splitlines(), start=1):
        if line_num in seen_lines:
            continue

        if not _is_sql_line(line):
            continue

        for pattern, vulnerability in patterns:
            if pattern.search(line):
                findings.append(
                    Finding(
                        file=file_path,
                        line=line_num,
                        vulnerability=vulnerability,
                        severity="Critical",
                        code=line.strip(),
                    )
                )
                seen_lines.add(line_num)
                break

    return findings
