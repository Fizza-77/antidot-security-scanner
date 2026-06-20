"""HTML report generation for scan results."""

import html
from datetime import datetime
from typing import Any

import pandas as pd

from scanner.scan_engine import count_by_severity
from ui.charts import (
    build_severity_per_file_chart,
    build_severity_pie,
    build_top_files_chart,
    build_type_chart,
)
from ui.vulnerability_catalog import get_vulnerability_info, vulnerability_category


def _fig_to_html(fig: Any) -> str:
    """Convert a Plotly figure to an embeddable HTML div."""
    return fig.to_html(full_html=False, include_plotlyjs="cdn")


def generate_html_report(findings: list[dict[str, Any]]) -> str:
    """
    Build a standalone AntiDot HTML scan report.

    Includes summary metrics, charts, findings table, and timestamp.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    severity_counts = count_by_severity(findings)
    total = len(findings)

    df = pd.DataFrame(findings)
    if not df.empty:
        df.columns = ["File", "Line", "Vulnerability", "Severity", "Code"]

    # Build chart HTML blocks
    charts_html = ""
    if not df.empty:
        charts_html = f"""
        <div class="charts-grid">
            <div class="chart-box">{_fig_to_html(build_type_chart(df))}</div>
            <div class="chart-box">{_fig_to_html(build_severity_pie(df))}</div>
            <div class="chart-box">{_fig_to_html(build_top_files_chart(df))}</div>
            <div class="chart-box">{_fig_to_html(build_severity_per_file_chart(df))}</div>
        </div>
        """

    # Findings table rows
    rows_html = ""
    for finding in findings:
        info = get_vulnerability_info(finding.get("vulnerability", ""))
        rows_html += f"""
        <tr>
            <td>{html.escape(str(finding.get('file', '')))}</td>
            <td>{finding.get('line', '')}</td>
            <td>{html.escape(vulnerability_category(finding.get('vulnerability', '')))}</td>
            <td class="sev-{finding.get('severity', '').lower()}">{finding.get('severity', '')}</td>
            <td><code>{html.escape(str(finding.get('code', '')))}</code></td>
            <td>{html.escape(info['explanation'][:120])}...</td>
        </tr>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AntiDot Scan Report - {timestamp}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0; padding: 2rem; background: #f5f5f5; color: #212529;
        }}
        .header {{
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            color: white; padding: 2rem; border-radius: 8px; margin-bottom: 2rem;
        }}
        .header h1 {{ margin: 0 0 0.5rem 0; }}
        .header .timestamp {{ color: #b0bec5; font-size: 0.9rem; }}
        .metrics {{
            display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;
            margin-bottom: 2rem;
        }}
        .metric-card {{
            background: white; padding: 1.25rem; border-radius: 8px;
            border: 1px solid #dee2e6; text-align: center;
        }}
        .metric-value {{ font-size: 2rem; font-weight: 700; }}
        .metric-label {{ color: #6c757d; font-size: 0.85rem; text-transform: uppercase; }}
        .charts-grid {{
            display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 2rem;
        }}
        .chart-box {{
            background: white; padding: 1rem; border-radius: 8px; border: 1px solid #dee2e6;
        }}
        table {{
            width: 100%; border-collapse: collapse; background: white;
            border-radius: 8px; overflow: hidden; font-size: 0.85rem;
        }}
        th {{
            background: #1a1a2e; color: white; padding: 0.75rem; text-align: left;
        }}
        td {{ padding: 0.6rem 0.75rem; border-bottom: 1px solid #eee; vertical-align: top; }}
        tr:hover {{ background: #f8f9fa; }}
        code {{ background: #f0f0f0; padding: 0.1rem 0.3rem; border-radius: 3px; font-size: 0.8rem; }}
        .sev-critical {{ color: #b71c1c; font-weight: 600; }}
        .sev-high {{ color: #e65100; font-weight: 600; }}
        .sev-medium {{ color: #f57f17; font-weight: 600; }}
        .section-title {{
            font-size: 1.2rem; font-weight: 600; margin: 1.5rem 0 1rem 0;
            padding-bottom: 0.5rem; border-bottom: 2px solid #1a1a2e;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>AntiDot Scan Report</h1>
        <div class="timestamp">Generated: {timestamp}</div>
    </div>

    <div class="metrics">
        <div class="metric-card">
            <div class="metric-value">{total}</div>
            <div class="metric-label">Total Findings</div>
        </div>
        <div class="metric-card">
            <div class="metric-value" style="color:#b71c1c">{severity_counts.get('Critical', 0)}</div>
            <div class="metric-label">Critical</div>
        </div>
        <div class="metric-card">
            <div class="metric-value" style="color:#e65100">{severity_counts.get('High', 0)}</div>
            <div class="metric-label">High</div>
        </div>
        <div class="metric-card">
            <div class="metric-value" style="color:#f57f17">{severity_counts.get('Medium', 0)}</div>
            <div class="metric-label">Medium</div>
        </div>
    </div>

    {charts_html}

    <div class="section-title">Detailed Findings</div>
    <table>
        <thead>
            <tr>
                <th>File</th><th>Line</th><th>Vulnerability</th>
                <th>Severity</th><th>Code</th><th>Explanation</th>
            </tr>
        </thead>
        <tbody>
            {rows_html if rows_html else '<tr><td colspan="6">No findings detected.</td></tr>'}
        </tbody>
    </table>
</body>
</html>"""
