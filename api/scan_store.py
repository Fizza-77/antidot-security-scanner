"""In-memory store for the latest scan session (persisted to disk)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from upload_service import UPLOADS_DIR

SESSION_FILE = UPLOADS_DIR / ".scan_session.json"


@dataclass
class ScanStore:
    """Holds the most recent scan results for API consumers."""

    project_root: Path | None = None
    project_name: str = "untitled-project"
    findings: list[dict[str, Any]] = field(default_factory=list)
    scanned_at: str | None = None

    def clear(self) -> None:
        self.project_root = None
        self.project_name = "untitled-project"
        self.findings = []
        self.scanned_at = None
        if SESSION_FILE.exists():
            SESSION_FILE.unlink()

    @property
    def has_scan(self) -> bool:
        return self.project_root is not None and self.project_root.exists()

    def persist(self) -> None:
        """Save session so uvicorn reload / API restart can restore it."""
        UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
        if not self.has_scan:
            if SESSION_FILE.exists():
                SESSION_FILE.unlink()
            return
        payload = {
            "project_root": str(self.project_root),
            "project_name": self.project_name,
            "findings": self.findings,
            "scanned_at": self.scanned_at,
        }
        SESSION_FILE.write_text(json.dumps(payload), encoding="utf-8")

    def restore(self) -> None:
        """Reload last session from disk if uploads still exist."""
        if not SESSION_FILE.exists():
            return
        try:
            data = json.loads(SESSION_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return

        root = Path(data["project_root"]) if data.get("project_root") else None
        if root is None or not root.exists():
            return

        self.project_root = root
        self.project_name = data.get("project_name", root.name or "uploaded-project")
        self.findings = data.get("findings", [])
        self.scanned_at = data.get("scanned_at")


store = ScanStore()
