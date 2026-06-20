"""Project explorer panel — file list and code viewer."""

import html
from pathlib import Path
from typing import Any

import streamlit as st

from ui.code_viewer import build_code_viewer_html, read_file_content
from ui.file_tree import build_file_tree, list_all_files
from ui.paths import normalize_path
from ui.styles import SEVERITY_EMOJI
from ui.vulnerability_catalog import (
    finding_summary,
    get_vulnerability_info,
    severity_class,
)


def _findings_for_file(findings: list[dict[str, Any]], file_path: str) -> list[dict[str, Any]]:
    """Return all findings for a given file path."""
    target = normalize_path(file_path)
    return [f for f in findings if normalize_path(f.get("file", "")) == target]


def _file_button_key(rel_path: str) -> str:
    """Build a safe Streamlit widget key from a relative file path."""
    return "file_" + rel_path.replace("\\", "/").replace("/", "_").replace(".", "_")


def render_simple_file_list(
    project_root: Path,
    findings: list[dict[str, Any]],
    selected_file: str | None,
) -> None:
    """
    Render a flat file explorer showing file names only.

    Lists all Python files from the uploaded project or extracted ZIP.
    """
    tree = build_file_tree(project_root, findings)
    all_files = list_all_files(tree)

    st.markdown(
        '<div class="section-title">📁 File Explorer</div>',
        unsafe_allow_html=True,
    )

    if not all_files:
        st.markdown(
            '<div class="explorer-panel empty-explorer">'
            "<em>No Python files found.</em></div>",
            unsafe_allow_html=True,
        )
        return

    st.markdown('<div class="explorer-panel file-name-list">', unsafe_allow_html=True)

    for file_entry in sorted(all_files, key=lambda f: f["rel_path"].lower()):
        display_name = file_entry["rel_path"].replace("\\", "/")
        has_issues = file_entry.get("count", 0) > 0
        is_selected = selected_file and normalize_path(selected_file) == normalize_path(
            file_entry["path"]
        )
        wrapper_class = "file-name-btn"
        if has_issues:
            wrapper_class += " has-issues"
        if is_selected:
            wrapper_class += " is-selected"

        st.markdown(f'<div class="{wrapper_class}">', unsafe_allow_html=True)
        if st.button(
            display_name,
            key=_file_button_key(file_entry["rel_path"]),
            type="primary" if is_selected else "secondary",
            use_container_width=True,
        ):
            st.session_state["selected_file"] = file_entry["path"]
            st.session_state["selected_line"] = None
            st.session_state["selected_finding_idx"] = None
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


def render_findings_list(
    findings: list[dict[str, Any]],
    selected_file: str | None,
) -> None:
    """Render clickable findings for the selected file (below code viewer)."""
    if not selected_file:
        return

    file_findings = _findings_for_file(findings, selected_file)
    if not file_findings:
        return

    st.markdown(
        '<div class="section-title">🚨 Findings in File</div>',
        unsafe_allow_html=True,
    )

    for idx, finding in enumerate(file_findings):
        label = finding_summary(finding)
        is_selected = st.session_state.get("selected_finding_idx") == idx

        st.markdown('<div class="finding-item-btn">', unsafe_allow_html=True)
        if st.button(
            label,
            key=f"finding_{_file_button_key(Path(selected_file).name)}_{idx}",
            type="primary" if is_selected else "secondary",
            use_container_width=True,
        ):
            st.session_state["selected_line"] = finding.get("line")
            st.session_state["selected_finding_idx"] = idx
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


def render_vulnerability_details(finding: dict[str, Any] | None) -> None:
    """Render the vulnerability details panel for a selected finding."""
    if not finding:
        st.markdown(
            '<div class="detail-panel" style="color:#57606a;">'
            "<em>👆 Select a finding to view details.</em></div>",
            unsafe_allow_html=True,
        )
        return

    info = get_vulnerability_info(finding.get("vulnerability", ""))
    severity = finding.get("severity", "Unknown")
    emoji = SEVERITY_EMOJI.get(severity, "⚪")
    badge_class = severity_class(severity)
    file_name = Path(finding.get("file", "")).name

    st.markdown(
        f"""
        <div class="detail-panel">
            <div class="detail-label">🚨 Vulnerability</div>
            <div class="detail-value"><strong>{emoji} {html.escape(info['name'])}</strong></div>

            <div class="detail-label">⚠️ Severity</div>
            <div class="detail-value">
                <span class="severity-badge {badge_class}">{severity}</span>
            </div>

            <div class="detail-label">📄 File</div>
            <div class="detail-value">{html.escape(file_name)}</div>

            <div class="detail-label">📍 Line Number</div>
            <div class="detail-value">{finding.get('line', '?')}</div>

            <div class="detail-label">Code Snippet</div>
            <div class="detail-value">
                <code style="background:#f6f8fa;padding:0.5rem 0.75rem;border:1px solid #e1e4e8;
                border-radius:6px;display:block;white-space:pre-wrap;font-size:0.85rem;">
                {html.escape(str(finding.get('code', '')))}</code>
            </div>

            <div class="detail-label">Explanation</div>
            <div class="detail-value">{html.escape(info['explanation'])}</div>

            <div class="detail-label">💡 Recommendation</div>
            <div class="detail-value">{html.escape(info['recommendation'])}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_code_viewer(
    selected_file: str | None,
    findings: list[dict[str, Any]],
) -> None:
    """Render the code viewer panel on the right side."""
    st.markdown(
        '<div class="section-title">📄 Code Viewer</div>',
        unsafe_allow_html=True,
    )

    if not selected_file:
        st.markdown(
            '<div class="code-viewer-panel empty-state">'
            '<div class="empty-icon">📂</div>'
            "<strong>Select a file</strong>"
            "<p>Choose a file from the explorer on the left.</p>"
            "</div>",
            unsafe_allow_html=True,
        )
        return

    selected_line = st.session_state.get("selected_line")
    file_name = Path(selected_file).name
    file_findings = _findings_for_file(findings, selected_file)
    issue_count = len(file_findings)

    st.caption(
        f"{'🚨 ' + str(issue_count) + ' issue(s)' if issue_count else '🟢 No issues'} "
        f"in **{file_name}**"
    )

    content = read_file_content(selected_file)
    if not content and Path(selected_file).exists():
        st.warning("File is empty.")
    elif not content:
        st.error("Could not read file content.")
        return

    viewer_html = build_code_viewer_html(
        content, file_findings, selected_line, file_name=file_name
    )
    st.markdown(f'<div class="code-viewer-panel">{viewer_html}</div>', unsafe_allow_html=True)


def render_code_panel(
    selected_file: str | None,
    findings: list[dict[str, Any]],
) -> None:
    """Render findings and vulnerability details below the code viewer row."""
    if not selected_file:
        return

    selected_line = st.session_state.get("selected_line")
    selected_finding_idx = st.session_state.get("selected_finding_idx")
    file_findings = _findings_for_file(findings, selected_file)

    render_findings_list(findings, selected_file)

    active_finding: dict[str, Any] | None = None
    if selected_finding_idx is not None and 0 <= selected_finding_idx < len(file_findings):
        active_finding = file_findings[selected_finding_idx]
    elif selected_line and file_findings:
        for f in file_findings:
            if f.get("line") == selected_line:
                active_finding = f
                break

    if active_finding or file_findings:
        st.markdown(
            '<div class="section-title">🛡️ Vulnerability Details</div>',
            unsafe_allow_html=True,
        )
        render_vulnerability_details(active_finding)


def render_main_workspace(
    project_root: Path,
    findings: list[dict[str, Any]],
) -> None:
    """
    Render the primary workspace below the homebar.

    Left: file explorer (file names only).
    Right: code viewer.
    """
    tree = build_file_tree(project_root, findings)
    all_files = list_all_files(tree)

    if not st.session_state.get("selected_file") and all_files:
        st.session_state["selected_file"] = all_files[0]["path"]

    selected_file = st.session_state.get("selected_file")

    st.markdown('<div class="workspace-row">', unsafe_allow_html=True)
    left_col, right_col = st.columns([3, 7], gap="medium")

    with left_col:
        st.markdown('<div class="workspace-left">', unsafe_allow_html=True)
        render_simple_file_list(project_root, findings, selected_file)
        st.markdown("</div>", unsafe_allow_html=True)

    with right_col:
        st.markdown('<div class="workspace-right">', unsafe_allow_html=True)
        render_code_viewer(selected_file, findings)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Findings & details below the split view
    if selected_file:
        render_code_panel(selected_file, findings)


# Backward-compatible alias
def render_code_explorer(project_root: Path, findings: list[dict[str, Any]]) -> None:
    """Render the main file explorer workspace."""
    render_main_workspace(project_root, findings)
