"""ANTIDOT FastAPI backend — wraps the Python security scanner."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from contextlib import asynccontextmanager

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from scan_store import store
from scanner_bridge import (
    build_summary,
    compute_security_score,
    list_project_files,
    read_file_content,
    resolve_file_path,
    run_project_scan,
    to_relative_path,
)
from upload_service import save_uploads


@asynccontextmanager
async def lifespan(app: FastAPI):
    store.restore()
    yield


app = FastAPI(
    title="ANTIDOT API",
    description="Security Anti-Pattern Scanner API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _require_scan() -> None:
    if not store.has_scan:
        raise HTTPException(status_code=404, detail="No scan available. Upload files first.")


def _findings_by_file(findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Group findings per file for upload response."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for finding in findings:
        fp = finding.get("file", "")
        grouped.setdefault(fp, []).append(finding)
    return [{"file": fp, "issues": issues} for fp, issues in sorted(grouped.items())]


def _empty_payload() -> dict[str, Any]:
    return {
        "findings": [],
        "summary": {"critical": 0, "high": 0, "medium": 0, "low": 0, "total": 0},
        "files": [],
        "project_name": "No project uploaded",
        "scanned_at": None,
        "security_score": None,
        "scan_history": [],
    }


def _full_payload() -> dict[str, Any]:
    """Build complete scan payload for dashboard endpoints."""
    if not store.has_scan:
        return _empty_payload()
    summary = build_summary(store.findings)
    return {
        "findings": store.findings,
        "summary": summary,
        "files": list_project_files(store.project_root, store.findings),
        "project_name": store.project_name,
        "scanned_at": store.scanned_at,
        "security_score": compute_security_score(store.findings),
        "scan_history": [
            {
                "date": "Today",
                "scans": 1,
                "findings": summary["total"],
            }
        ],
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "antidot-api"}


@app.post("/scan/upload")
async def scan_upload(files: list[UploadFile] = File(...)) -> dict[str, Any]:
    """Upload .py / .zip files, run scan, return structured results."""
    if not files:
        raise HTTPException(status_code=400, detail="No files uploaded.")

    project_root = await save_uploads(files)
    findings = run_project_scan(project_root)

    store.project_root = project_root
    store.findings = findings
    store.project_name = project_root.name or "uploaded-project"
    store.scanned_at = datetime.now(timezone.utc).isoformat()
    store.persist()

    summary = build_summary(findings)
    explorer_files = list_project_files(project_root, findings)
    return {
        "findings": findings,
        "summary": summary,
        "files": explorer_files,
        "files_by_issue": _findings_by_file(findings),
        "project_name": store.project_name,
        "scanned_at": store.scanned_at,
        "security_score": compute_security_score(findings),
    }


@app.get("/scan/results")
def scan_results() -> dict[str, Any]:
    """Return latest scan results (dashboard compatibility)."""
    return _full_payload()


@app.get("/summary")
def summary() -> dict[str, Any]:
    """Return aggregated dashboard statistics."""
    return _full_payload()


@app.get("/files")
def get_files() -> dict[str, Any]:
    """Return scanned project file structure."""
    if not store.has_scan:
        return {"files": []}
    return {"files": list_project_files(store.project_root, store.findings)}


@app.get("/file/{file_path:path}")
def get_file(file_path: str) -> dict[str, Any]:
    """Return file content and vulnerabilities for a given relative path."""
    _require_scan()
    assert store.project_root is not None

    resolved = resolve_file_path(store.project_root, file_path)
    if resolved is None:
        raise HTTPException(status_code=404, detail=f"File not found: {file_path}")

    rel = to_relative_path(str(resolved), store.project_root)
    file_findings = [f for f in store.findings if f.get("file") == rel]

    return {
        "id": rel,
        "path": rel,
        "name": resolved.name,
        "content": read_file_content(resolved),
        "findings": file_findings,
        "vulnerabilities": file_findings,
    }
