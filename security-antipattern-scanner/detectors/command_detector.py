"""Detector for command injection via os.system and subprocess."""

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner.result_model import Finding

# Command execution patterns
COMMAND_PATTERNS = [
    (re.compile(r"\bos\.system\s*\("), "os.system()"),
    (re.compile(r"\bsubprocess\.run\s*\("), "subprocess.run()"),
    (re.compile(r"\bsubprocess\.call\s*\("), "subprocess.call()"),
    (re.compile(r"\bsubprocess\.Popen\s*\("), "subprocess.Popen()"),
]

# Indicators that user input or variables may be passed to the command
USER_INPUT_INDICATORS = re.compile(
    r"(input\s*\(|request\.|argv|args\.|getenv|environ|"
    r"\+|f[\"']|%s|\.format\s*\()",
    re.IGNORECASE,
)


def detect(file_path: str, content: str) -> list["Finding"]:
    """
    Detect command injection risks from os.system and subprocess usage.

    Flags cases where variables or user input may be passed to commands.

    Args:
        file_path: Path to the file being scanned.
        content: Source code content of the file.

    Returns:
        List of findings for command injection anti-patterns.
    """
    from scanner.result_model import Finding

    findings: list[Finding] = []
    lines = content.splitlines()

    for line_num, line in enumerate(lines, start=1):
        for pattern, label in COMMAND_PATTERNS:
            if pattern.search(line):
                # Check current line and surrounding context for user input
                context_start = max(0, line_num - 2)
                context_end = min(len(lines), line_num + 2)
                context = "\n".join(lines[context_start:context_end])

                has_user_input = bool(USER_INPUT_INDICATORS.search(context))
                detail = (
                    f"Command Injection: {label} with potential user input"
                    if has_user_input
                    else f"Command Injection: {label}"
                )

                findings.append(
                    Finding(
                        file=file_path,
                        line=line_num,
                        vulnerability=detail,
                        severity="Critical",
                        code=line.strip(),
                    )
                )
                break  # One finding per line per pattern group

    return findings
