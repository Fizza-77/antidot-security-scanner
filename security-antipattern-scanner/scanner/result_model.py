"""Common data model for security scan findings."""

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class Finding:
    """Represents a single security anti-pattern finding."""

    file: str
    line: int
    vulnerability: str
    severity: str
    code: str

    def to_dict(self) -> dict[str, Any]:
        """Convert finding to a plain dictionary."""
        return asdict(self)
