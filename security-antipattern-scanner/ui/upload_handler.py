"""Handle single-file, multi-file, and ZIP project uploads."""

import io
import shutil
import zipfile
from pathlib import Path
from typing import Any

UPLOAD_KIND_ZIP = "zip"
UPLOAD_KIND_SINGLE_PY = "single_py"
UPLOAD_KIND_MULTI_PY = "multi_py"


def detect_upload_kind(uploaded_files: list[Any]) -> str:
    """
    Determine whether the upload is a ZIP archive, single .py file, or multiple files.

    Args:
        uploaded_files: List of Streamlit UploadedFile objects.

    Returns:
        One of 'zip', 'single_py', or 'multi_py'.
    """
    if len(uploaded_files) == 1:
        name = uploaded_files[0].name.lower()
        if name.endswith(".zip"):
            return UPLOAD_KIND_ZIP
        if name.endswith(".py"):
            return UPLOAD_KIND_SINGLE_PY

    return UPLOAD_KIND_MULTI_PY


def clear_directory(dest: Path) -> None:
    """Remove all contents of a directory and recreate it."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)


def save_uploaded_files(
    uploaded_files: list[Any],
    dest: Path,
) -> tuple[Path, str]:
    """
    Persist uploaded files to disk based on detected upload kind.

    Args:
        uploaded_files: Streamlit uploaded file objects.
        dest: Target uploads directory.

    Returns:
        Tuple of (project_root_path, upload_kind).
    """
    clear_directory(dest)
    kind = detect_upload_kind(uploaded_files)

    if kind == UPLOAD_KIND_ZIP:
        uploaded_file = uploaded_files[0]
        with zipfile.ZipFile(io.BytesIO(uploaded_file.getvalue()), "r") as zf:
            zf.extractall(dest)

        entries = [p for p in dest.iterdir() if p.name != ".gitkeep"]
        if len(entries) == 1 and entries[0].is_dir():
            return entries[0], kind
        return dest, kind

    # Single or multiple .py files — preserve relative paths when provided
    for uploaded_file in uploaded_files:
        file_path = dest / uploaded_file.name
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_bytes(uploaded_file.getvalue())

    return dest, kind


def upload_signature(uploaded_files: list[Any]) -> tuple[tuple[str, int], ...]:
    """Build a hashable signature for caching scan results."""
    return tuple((f.name, f.size) for f in uploaded_files)
