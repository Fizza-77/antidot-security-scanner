"""Handle file uploads for the FastAPI backend."""

from __future__ import annotations

import io
import shutil
import zipfile
from pathlib import Path

from fastapi import UploadFile

UPLOADS_DIR = Path(__file__).resolve().parent.parent / ".antidot_uploads"


def clear_directory(dest: Path) -> None:
    """Remove and recreate a directory."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)


def _is_zip(upload: UploadFile) -> bool:
    return (upload.filename or "").lower().endswith(".zip")


async def save_uploads(files: list[UploadFile], dest: Path | None = None) -> Path:
    """
    Persist uploaded .py files or a ZIP archive.

    Returns the project root path used for scanning.
    """
    target = dest or UPLOADS_DIR
    clear_directory(target)

    if len(files) == 1 and _is_zip(files[0]):
        content = await files[0].read()
        with zipfile.ZipFile(io.BytesIO(content), "r") as zf:
            zf.extractall(target)
        entries = [p for p in target.iterdir() if p.name != ".gitkeep"]
        if len(entries) == 1 and entries[0].is_dir():
            return entries[0]
        return target

    for upload in files:
        filename = Path(upload.filename or "uploaded.py").name
        file_path = target / filename
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_bytes(await upload.read())

    return target
