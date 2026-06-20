"""ANTIDOT – Security Anti-Pattern Scanner (Streamlit UI)."""

import html
import json
from datetime import datetime
from pathlib import Path
from typing import Any

import streamlit as st

from scanner.scan_engine import run_scan
from ui.code_viewer import build_code_viewer_html, read_file_content
from ui.file_tree import build_file_tree, list_all_files
from ui.paths import normalize_path
from ui.styles import GLOBAL_CSS
from ui.upload_handler import save_uploaded_files, upload_signature
from ui.vulnerability_catalog import vulnerability_category

BASE_DIR = Path(__file__).resolve().parent
UPLOADS_DIR = BASE_DIR / "uploads"
REPORTS_DIR = BASE_DIR / "reports"

UPLOADS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# Six tracked anti-patterns with default severity tier
ANTIPATTERNS: list[dict[str, str]] = [
    {"id": "Eval Injection", "name": "Eval Injection", "severity": "Critical", "color": "#ff4d4d"},
    {"id": "Command Injection", "name": "Command Injection", "severity": "Critical", "color": "#ff4d4d"},
    {"id": "SQL Injection", "name": "SQL Injection", "severity": "Critical", "color": "#ff4d4d"},
    {"id": "HTTP without TLS", "name": "HTTP without TLS", "severity": "Medium", "color": "#ffd24d"},
    {"id": "Deployment with Debug=True", "name": "Debug=True", "severity": "Medium", "color": "#ffd24d"},
    {"id": "No Certificate Validation", "name": "No Certificate Validation", "severity": "High", "color": "#ffa64d"},
]

SEVERITY_COLORS = {
    "Critical": "#ff4d4d",
    "High": "#ffa64d",
    "Medium": "#ffd24d",
    "Safe": "#4CAF50",
}

APP_CSS = """
<style>
    .antidot-header {
        background: linear-gradient(135deg, #0e1117 0%, #1a2332 100%);
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 0.85rem 1.5rem;
        margin-bottom: 1.25rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .antidot-brand {
        font-size: 1.65rem;
        font-weight: 800;
        color: #000000;
        letter-spacing: 0.04em;
        margin: 0;
    }
    .antidot-upload-wrap {
        display: flex;
        justify-content: flex-end;
        align-items: center;
    }
    .antidot-upload-wrap label {
        display: block !important;
        color: #24292f !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        text-align: right !important;
        width: 100%;
        margin-bottom: 0.2rem !important;
    }
    .antidot-upload-wrap [data-testid="stFileUploader"] section { padding: 0; }
    .antidot-upload-wrap [data-testid="stFileUploaderDropzone"] {
        display: none !important;
    }
    .antidot-upload-wrap button {
        background: #0969da !important;
        color: #fff !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.1rem !important;
    }
    .antidot-upload-wrap button:hover { background: #0550ae !important; }
    .panel-title {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #57606a;
        margin: 0 0 0.5rem 0;
        padding-bottom: 0.35rem;
        border-bottom: 2px solid #e1e4e8;
    }
    .explorer-box {
        background: #f6f8fa;
        border: 1px solid #d0d7de;
        border-radius: 8px;
        padding: 0.5rem;
        max-height: 68vh;
        overflow-y: auto;
    }
    .file-row-btn button {
        text-align: left !important;
        font-family: 'SF Mono', Consolas, monospace !important;
        font-size: 0.82rem !important;
        border-radius: 6px !important;
        padding: 0.35rem 0.6rem !important;
    }
    .file-row-btn.has-vuln button {
        background: #ffebe9 !important;
        color: #cf222e !important;
        border: 1px solid #ff8182 !important;
    }
    .file-row-btn.clean button {
        background: #ffffff !important;
        color: #1a7f37 !important;
        border: 1px solid #d0d7de !important;
    }
    .file-row-btn.selected button {
        box-shadow: inset 3px 0 0 #0969da !important;
        font-weight: 700 !important;
    }
    .viewer-box {
        border: 1px solid #d0d7de;
        border-radius: 8px;
        min-height: 68vh;
        background: #ffffff;
    }
    .overview-section {
        margin-top: 1.5rem;
        padding-top: 0.5rem;
        border-top: 2px solid #e1e4e8;
    }
    .overview-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #24292f;
        margin-bottom: 1rem;
    }
    .pattern-card {
        background: #ffffff;
        border: 1px solid #d0d7de;
        border-radius: 8px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.65rem;
        box-shadow: 0 1px 2px rgba(0,0,0,0.04);
    }
    .pattern-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.45rem;
    }
    .pattern-name {
        font-weight: 600;
        font-size: 0.92rem;
        color: #24292f;
    }
    .pattern-badge {
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        padding: 0.15rem 0.5rem;
        border-radius: 12px;
        color: #fff;
    }
    .pattern-count {
        font-size: 0.8rem;
        color: #57606a;
        margin-bottom: 0.35rem;
    }
    .empty-hero {
        text-align: center;
        padding: 3rem 2rem;
        background: #f6f8fa;
        border: 1px dashed #d0d7de;
        border-radius: 12px;
        color: #57606a;
    }
</style>
"""


def init_session_state() -> None:
    """Initialize session state defaults."""
    defaults: dict[str, Any] = {
        "findings": None,
        "project_root": None,
        "selected_file": None,
        "upload_signature": None,
        "scan_complete": False,
        "file_findings_map": {},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def group_findings_by_file(findings: list[dict]) -> dict[str, list[dict]]:
    """Build file → findings mapping keyed by normalized path."""
    grouped: dict[str, list[dict]] = {}
    for finding in findings:
        key = normalize_path(finding.get("file", ""))
        grouped.setdefault(key, []).append(finding)
    return grouped


def match_antipattern(finding: dict, pattern_id: str) -> bool:
    """Return True if a finding belongs to an anti-pattern category."""
    category = vulnerability_category(finding.get("vulnerability", ""))
    if category == pattern_id:
        return True
    if pattern_id == "Deployment with Debug=True" and "Debug" in category:
        return True
    return pattern_id.lower() in finding.get("vulnerability", "").lower()


def count_antipattern(findings: list[dict], pattern_id: str) -> int:
    """Count occurrences of an anti-pattern across all files."""
    return sum(1 for f in findings if match_antipattern(f, pattern_id))


def progress_for_pattern(count: int, severity: str) -> float:
    """Compute progress bar value from occurrence count and severity weight."""
    if count == 0:
        return 0.0
    if severity == "Critical":
        return min(1.0, 0.8 + count * 0.04)
    if severity == "High":
        return min(0.7, 0.4 + count * 0.05)
    return min(0.4, 0.1 + count * 0.06)


def save_json_report(findings: list[dict]) -> None:
    """Persist scan results to reports directory."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = REPORTS_DIR / f"scan_report_{timestamp}.json"
    path.write_text(json.dumps(findings, indent=2), encoding="utf-8")


def run_scan_if_needed(uploaded_files: list) -> None:
    """Scan only when upload changes; cache results in session_state."""
    sig = upload_signature(uploaded_files)
    if st.session_state.get("upload_signature") == sig and st.session_state.get("scan_complete"):
        return

    with st.spinner("ANTIDOT is analyzing your project..."):
        project_root, _ = save_uploaded_files(uploaded_files, UPLOADS_DIR)
        findings = run_scan(project_root)
        save_json_report(findings)

        st.session_state["findings"] = findings
        st.session_state["project_root"] = str(project_root)
        st.session_state["upload_signature"] = sig
        st.session_state["scan_complete"] = True
        st.session_state["file_findings_map"] = group_findings_by_file(findings)
        st.session_state["selected_file"] = None

    st.toast(f"Scan complete — {len(findings)} finding(s).", icon="🛡️")


def render_header() -> list | None:
    """Top bar: ANTIDOT branding left, upload CTA right."""
    col_brand, col_upload = st.columns([3, 1], vertical_alignment="center")

    with col_brand:
        st.markdown('<p class="antidot-brand">🛡️ ANTIDOT</p>', unsafe_allow_html=True)

    with col_upload:
        st.markdown('<div class="antidot-upload-wrap">', unsafe_allow_html=True)
        uploaded = st.file_uploader(
            "📤 Upload Files",
            type=["zip", "py"],
            accept_multiple_files=True,
            label_visibility="visible",
            key="antidot_upload",
        )
        st.markdown("</div>", unsafe_allow_html=True)

    return uploaded


def _file_key(rel_path: str) -> str:
    return "f_" + rel_path.replace("\\", "_").replace("/", "_").replace(".", "_")


def render_file_explorer(
    project_root: Path,
    findings: list[dict],
    selected_file: str | None,
) -> None:
    """Left panel: file list with vulnerability counts and status icons."""
    st.markdown('<p class="panel-title">📁 File Explorer</p>', unsafe_allow_html=True)

    tree = build_file_tree(project_root, findings)
    all_files = list_all_files(tree)

    if not all_files:
        st.markdown('<div class="explorer-box"><em>No Python files found.</em></div>', unsafe_allow_html=True)
        return

    st.markdown('<div class="explorer-box">', unsafe_allow_html=True)
    for entry in sorted(all_files, key=lambda f: f["rel_path"].lower()):
        name = Path(entry["rel_path"]).name
        count = entry.get("count", 0)
        icon = "🔴" if count > 0 else "🟢"
        label = f"{icon} {name} ({count})"
        is_selected = selected_file and normalize_path(selected_file) == normalize_path(entry["path"])

        css = "file-row-btn"
        css += " has-vuln" if count > 0 else " clean"
        if is_selected:
            css += " selected"

        st.markdown(f'<div class="{css}">', unsafe_allow_html=True)
        if st.button(label, key=_file_key(entry["rel_path"]), use_container_width=True):
            st.session_state["selected_file"] = entry["path"]
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


def render_code_viewer(selected_file: str | None, findings: list[dict]) -> None:
    """Right panel: source code with red vulnerability line highlights."""
    st.markdown('<p class="panel-title">📄 Code Viewer</p>', unsafe_allow_html=True)

    if not selected_file:
        st.markdown(
            '<div class="viewer-box empty-hero"><strong>Select a file</strong>'
            "<br><small>Click a file in the explorer to view its source.</small></div>",
            unsafe_allow_html=True,
        )
        return

    file_key = normalize_path(selected_file)
    file_findings = st.session_state.get("file_findings_map", {}).get(file_key, [])
    if not file_findings:
        file_findings = [f for f in findings if normalize_path(f.get("file", "")) == file_key]

    file_name = Path(selected_file).name
    content = read_file_content(selected_file)

    if not content and Path(selected_file).exists():
        st.warning("File is empty.")
        return
    if not content:
        st.error("Unable to read file.")
        return

    st.caption(f"**{file_name}** — {len(file_findings)} issue(s) detected")
    viewer_html = build_code_viewer_html(content, file_findings, file_name=file_name)
    st.markdown(f'<div class="viewer-box">{viewer_html}</div>', unsafe_allow_html=True)


def render_antipattern_overview(findings: list[dict]) -> None:
    """Vertical security anti-pattern dashboard with progress bars."""
    st.markdown('<div class="overview-section">', unsafe_allow_html=True)
    st.markdown(
        '<p class="overview-title">Security Anti-Pattern Overview</p>',
        unsafe_allow_html=True,
    )

    for pattern in ANTIPATTERNS:
        pid = pattern["id"]
        name = pattern["name"]
        severity = pattern["severity"]
        color = pattern.get("color", SEVERITY_COLORS.get(severity, "#4CAF50"))
        count = count_antipattern(findings, pid)
        progress = progress_for_pattern(count, severity)
        bar_color = color if count > 0 else SEVERITY_COLORS["Safe"]

        st.markdown(
            f"""
            <div class="pattern-card">
                <div class="pattern-card-header">
                    <span class="pattern-name">{html.escape(name)}</span>
                    <span class="pattern-badge" style="background:{color};">{severity}</span>
                </div>
                <div class="pattern-count">
                    {count} occurrence{"s" if count != 1 else ""} across project
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(progress, text=f"{'Risk detected' if count else 'No issues'} — {int(progress * 100)}%")

    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    """ANTIDOT application entry point."""
    st.set_page_config(
        page_title="ANTIDOT",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    init_session_state()
    st.markdown(GLOBAL_CSS + APP_CSS, unsafe_allow_html=True)

    st.markdown(
        '<div style="background:#ffffff;'
        'border:1px solid #d0d7de;border-radius:10px;padding:0.85rem 1.5rem;'
        'margin-bottom:1.25rem;">',
        unsafe_allow_html=True,
    )
    uploaded_files = render_header()
    st.markdown("</div>", unsafe_allow_html=True)

    if not uploaded_files:
        st.markdown(
            """
            <div class="empty-hero">
                <div style="font-size:2.5rem;">🛡️</div>
                <strong>ANTIDOT Security Scanner</strong>
                <p>Click <strong>📤 Upload Files</strong> to analyze .py files or ZIP projects.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    sig = upload_signature(uploaded_files)
    if st.session_state.get("upload_signature") != sig:
        st.session_state["scan_complete"] = False

    run_scan_if_needed(uploaded_files)

    findings: list[dict] = st.session_state.get("findings") or []
    project_root = st.session_state.get("project_root")
    if not project_root:
        return

    root = Path(project_root)
    tree = build_file_tree(root, findings)
    all_files = list_all_files(tree)

    if not st.session_state.get("selected_file") and all_files:
        st.session_state["selected_file"] = all_files[0]["path"]

    selected_file = st.session_state.get("selected_file")

    # VS Code-style main workspace
    with st.container():
        left, right = st.columns([3, 7], gap="medium")
        with left:
            render_file_explorer(root, findings, selected_file)
        with right:
            render_code_viewer(selected_file, findings)

    render_antipattern_overview(findings)


if __name__ == "__main__":
    main()
