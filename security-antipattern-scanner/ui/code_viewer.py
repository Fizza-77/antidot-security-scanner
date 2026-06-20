"""Custom HTML code viewer with vulnerability line highlighting."""

import html
from pathlib import Path
from typing import Any

# Red highlight for any line containing a code smell / finding
SMELL_LINE_BG = "#ffcccc"
SMELL_LINE_BORDER = "#ff4d4d"
SMELL_LINE_NUM_BG = "#ffb3b3"


def build_code_viewer_html(
    content: str,
    file_findings: list[dict[str, Any]],
    selected_line: int | None = None,
    file_name: str = "",
) -> str:
    """
    Build scrollable HTML code viewer with line numbers and red smell highlights.

    Lines with findings are marked red; the selected line gets a stronger border.
    """
    findings_by_line: dict[int, list[dict[str, Any]]] = {}
    for finding in file_findings:
        line = int(finding.get("line", 0))
        if line > 0:
            findings_by_line.setdefault(line, []).append(finding)

    lines = content.splitlines()
    if not lines:
        lines = [""]

    html_lines: list[str] = ['<div class="code-viewer-wrap">']
    if file_name:
        html_lines.append(
            f'<div class="code-viewer-header">📄 {html.escape(file_name)}</div>'
        )
    html_lines.append('<div class="code-viewer">')

    for line_num, line_text in enumerate(lines, start=1):
        has_smell = line_num in findings_by_line
        selected_class = " selected" if selected_line == line_num else ""
        smell_class = " smell-line" if has_smell else ""

        if has_smell:
            bg = SMELL_LINE_BG
            line_num_bg = SMELL_LINE_NUM_BG
            border = f"border-left: 3px solid {SMELL_LINE_BORDER};"
        else:
            bg = "#ffffff"
            line_num_bg = "#f6f8fa"
            border = "border-left: 3px solid transparent;"

        escaped = html.escape(line_text) if line_text else "&nbsp;"

        html_lines.append(
            f'<div class="code-line{smell_class}{selected_class}" id="line-{line_num}" '
            f'style="background-color:{bg};{border}">'
            f'<span class="line-num" style="background:{line_num_bg};">{line_num}</span>'
            f'<span class="code-text">{escaped}</span>'
            f"</div>"
        )

    html_lines.append("</div></div>")
    return "\n".join(html_lines)


def read_file_content(file_path: str) -> str:
    """Read file content with safe encoding fallback."""
    path = Path(file_path)
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        try:
            return path.read_text(encoding="latin-1")
        except OSError:
            return ""
    except OSError:
        return ""
