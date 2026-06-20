"""Shared CSS design system for the AntiDot UI."""

# Severity palette
SEVERITY_COLOR = {
    "Critical": "#ff4d4d",
    "High": "#ffa64d",
    "Medium": "#ffd24d",
    "Low": "#90caf9",
}

SEVERITY_BG = {
    "Critical": "#ffe0e0",
    "High": "#fff0e0",
    "Medium": "#fff8e0",
    "Low": "#ffffff",
    "None": "#ffffff",
}

SEVERITY_BORDER = {
    "Critical": "#ff4d4d",
    "High": "#ffa64d",
    "Medium": "#ffd24d",
    "Low": "#90caf9",
}

SEVERITY_EMOJI = {
    "Critical": "🔴",
    "High": "⚠️",
    "Medium": "ℹ️",
    "Low": "🔵",
}

GLOBAL_CSS = """
<style>
    /* ── Base layout ─────────────────────────────────────────── */
    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }

    /* Hide Streamlit deploy/menu clutter */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    /* Hide sidebar entirely */
    [data-testid="stSidebar"] { display: none; }
    [data-testid="stSidebarCollapsedControl"] { display: none; }
    section[data-testid="stSidebar"] + section {
        margin-left: 0 !important;
        max-width: 100% !important;
    }

    /* ── Header ────────────────────────────────────────────────── */
    .app-header-bar {
        background: linear-gradient(135deg, #0e1117 0%, #1a2332 50%, #0d2137 100%);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 1.25rem 1.75rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
    }
    .app-header-brand h1 {
        color: #ffffff;
        margin: 0;
        font-size: 1.75rem;
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    .app-header-brand p {
        color: #8b949e;
        margin: 0.35rem 0 0 0;
        font-size: 0.95rem;
    }
    .header-add-files-cta {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        justify-content: center;
    }
    .header-add-files-cta label {
        color: #58a6ff !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        text-align: right !important;
        width: 100%;
        margin-bottom: 0.15rem !important;
    }
    .header-add-files-cta [data-testid="stFileUploader"] {
        width: 100%;
    }
    .header-add-files-cta [data-testid="stFileUploader"] section {
        padding: 0;
    }
    .header-add-files-cta [data-testid="stFileUploaderDropzone"] {
        background: transparent !important;
        border: 1px solid #58a6ff !important;
        border-radius: 8px !important;
        padding: 0.35rem 0.75rem !important;
        min-height: unset !important;
    }
    .header-add-files-cta [data-testid="stFileUploaderDropzone"]:hover {
        background: rgba(88, 166, 255, 0.12) !important;
    }
    .header-add-files-cta [data-testid="stFileUploaderDropzone"] div,
    .header-add-files-cta [data-testid="stFileUploaderDropzone"] span {
        color: #8b949e !important;
        font-size: 0.75rem !important;
    }
    .header-add-files-cta [data-testid="stFileUploaderDropzone"] button {
        background: transparent !important;
        border: none !important;
        color: #58a6ff !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
    }
    .header-status {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        min-height: 2.4rem;
        margin-top: 0.35rem;
    }
    .app-header {
        background: linear-gradient(135deg, #0e1117 0%, #1a2332 50%, #0d2137 100%);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
    }
    .app-header h1 {
        color: #ffffff;
        margin: 0;
        font-size: 1.75rem;
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    .app-header p {
        color: #8b949e;
        margin: 0.35rem 0 0 0;
        font-size: 0.95rem;
    }

    /* ── Metric cards ──────────────────────────────────────────── */
    .metrics-row {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background: #ffffff;
        border: 1px solid #e1e4e8;
        border-radius: 10px;
        padding: 1.1rem 1.25rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        transition: box-shadow 0.2s ease, transform 0.2s ease;
    }
    .metric-card:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transform: translateY(-1px);
    }
    .metric-card .metric-icon {
        font-size: 1.4rem;
        margin-bottom: 0.35rem;
    }
    .metric-card .metric-value {
        font-size: 2rem;
        font-weight: 700;
        line-height: 1.1;
        color: #0e1117;
    }
    .metric-card .metric-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #6e7781;
        margin-top: 0.25rem;
        font-weight: 600;
    }
    .metric-card.total  { border-top: 3px solid #0969da; }
    .metric-card.critical { border-top: 3px solid #ff4d4d; }
    .metric-card.high { border-top: 3px solid #ffa64d; }
    .metric-card.medium { border-top: 3px solid #ffd24d; }
    .metric-card.critical .metric-value { color: #cf222e; }
    .metric-card.high .metric-value { color: #bc4c00; }
    .metric-card.medium .metric-value { color: #9a6700; }

    /* ── Section headers ───────────────────────────────────────── */
    .section-title {
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #57606a;
        margin: 0 0 0.6rem 0;
        padding-bottom: 0.4rem;
        border-bottom: 2px solid #e1e4e8;
    }
    .panel-card {
        background: #ffffff;
        border: 1px solid #e1e4e8;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        margin-bottom: 0.75rem;
    }

    /* ── Workspace layout ──────────────────────────────────────── */
    .workspace-row {
        margin-bottom: 1rem;
    }
    .workspace-left {
        min-height: 70vh;
    }
    .workspace-right {
        min-height: 70vh;
    }
    .code-viewer-panel {
        width: 100%;
    }
    .code-line.smell-line {
        background-color: #ffcccc !important;
        border-left: 3px solid #ff4d4d !important;
    }
    .code-line.smell-line .line-num {
        background-color: #ffb3b3 !important;
        color: #8b0000 !important;
        font-weight: 600;
    }
    .code-line.smell-line.selected {
        box-shadow: inset 0 0 0 2px #cf222e;
        border-left: 4px solid #cf222e !important;
    }
    .code-viewer-panel .code-viewer-wrap {
        min-height: 65vh;
    }
    .code-viewer-panel .code-viewer {
        max-height: 65vh;
        min-height: 55vh;
    }

    /* ── Explorer ──────────────────────────────────────────────── */
    .explorer-panel {
        background: #f6f8fa;
        border: 1px solid #d0d7de;
        border-radius: 10px;
        padding: 0.75rem;
        max-height: 72vh;
        overflow-y: auto;
    }
    .file-name-list {
        padding: 0.5rem;
    }
    .file-name-btn button {
        width: 100%;
        text-align: left;
        font-family: 'SF Mono', 'Consolas', 'Monaco', monospace;
        font-size: 0.84rem;
        padding: 0.4rem 0.7rem;
        border-radius: 6px;
        border: 1px solid transparent !important;
        background: transparent !important;
        color: #24292f !important;
        font-weight: 500;
        transition: background 0.15s ease, border-color 0.15s ease;
    }
    .file-name-btn button:hover {
        background: #eaeef2 !important;
        border-color: #d0d7de !important;
    }
    .file-name-btn button[kind="primary"] {
        background: #ddf4ff !important;
        border-color: #0969da !important;
        color: #0969da !important;
        font-weight: 600;
    }
    .file-name-btn.has-issues button {
        background: #ffebe9 !important;
        border-color: #ff4d4d !important;
        color: #cf222e !important;
        font-weight: 600;
    }
    .file-name-btn.has-issues button:hover {
        background: #ffd8d8 !important;
        border-color: #cf222e !important;
    }
    .file-name-btn.has-issues.is-selected button,
    .file-name-btn.has-issues button[kind="primary"] {
        background: #ffcccc !important;
        border-color: #cf222e !important;
        color: #8b0000 !important;
        box-shadow: inset 3px 0 0 #ff4d4d;
    }
    .empty-explorer {
        text-align: center;
        color: #6e7781;
        padding: 1.5rem 1rem;
    }
    .tree-folder {
        font-weight: 600;
        color: #24292f;
        padding: 0.2rem 0;
        font-family: 'SF Mono', 'Consolas', 'Monaco', monospace;
        font-size: 0.82rem;
    }
    .tree-file-btn button,
    .finding-item-btn button {
        width: 100%;
        text-align: left;
        font-family: 'SF Mono', 'Consolas', monospace;
        font-size: 0.8rem;
        padding: 0.35rem 0.65rem;
        border-radius: 6px;
        border: 1px solid #d0d7de !important;
        transition: background 0.15s ease;
    }
    .tree-file-btn button:hover,
    .finding-item-btn button:hover {
        background: #eaeef2 !important;
        border-color: #0969da !important;
    }

    /* ── Code viewer ───────────────────────────────────────────── */
    .code-viewer-wrap {
        border: 1px solid #d0d7de;
        border-radius: 10px;
        overflow: hidden;
        background: #ffffff;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .code-viewer-header {
        background: #f6f8fa;
        border-bottom: 1px solid #d0d7de;
        padding: 0.5rem 1rem;
        font-size: 0.8rem;
        color: #57606a;
        font-family: 'SF Mono', 'Consolas', monospace;
    }
    .code-viewer {
        font-family: 'SF Mono', 'Consolas', 'Monaco', 'Courier New', monospace;
        font-size: 13px;
        line-height: 1.6;
        max-height: 58vh;
        overflow-y: auto;
        background: #ffffff;
    }
    .code-line {
        display: flex;
        white-space: pre;
        min-height: 1.6em;
        border-left: 3px solid transparent;
        transition: filter 0.12s ease;
    }
    .code-line:hover {
        filter: brightness(0.96);
        box-shadow: inset 0 0 0 1px rgba(9,105,218,0.15);
    }
    .code-line.selected {
        border-left: 3px solid #0969da !important;
        box-shadow: inset 0 0 0 1px #0969da;
    }
    .line-num {
        display: inline-block;
        width: 52px;
        min-width: 52px;
        text-align: right;
        padding-right: 14px;
        color: #8b949e;
        user-select: none;
        background: #f6f8fa;
        border-right: 1px solid #e1e4e8;
    }
    .code-text {
        padding-left: 14px;
        flex: 1;
        overflow-x: auto;
        color: #24292f;
    }

    /* ── Finding cards ─────────────────────────────────────────── */
    .severity-group-title {
        font-size: 1rem;
        font-weight: 700;
        margin: 1.25rem 0 0.75rem 0;
        padding: 0.5rem 0.75rem;
        border-radius: 8px;
    }
    .severity-group-critical {
        background: #ffebe9;
        color: #cf222e;
        border-left: 4px solid #ff4d4d;
    }
    .severity-group-high {
        background: #fff8f0;
        color: #bc4c00;
        border-left: 4px solid #ffa64d;
    }
    .severity-group-medium {
        background: #fffbeb;
        color: #9a6700;
        border-left: 4px solid #ffd24d;
    }
    .finding-card {
        background: #ffffff;
        border: 1px solid #d0d7de;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
        transition: box-shadow 0.2s ease, border-color 0.2s ease;
    }
    .finding-card:hover {
        box-shadow: 0 4px 14px rgba(0,0,0,0.1);
        border-color: #0969da;
    }
    .finding-card-title {
        font-size: 1rem;
        font-weight: 600;
        color: #24292f;
        margin-bottom: 0.6rem;
    }
    .finding-card-meta {
        font-size: 0.85rem;
        color: #57606a;
        line-height: 1.7;
    }
    .finding-card-code {
        background: #f6f8fa;
        border: 1px solid #e1e4e8;
        border-radius: 6px;
        padding: 0.5rem 0.75rem;
        margin-top: 0.6rem;
        font-family: 'SF Mono', 'Consolas', monospace;
        font-size: 0.8rem;
        color: #24292f;
        overflow-x: auto;
    }
    .severity-badge {
        display: inline-block;
        padding: 0.2rem 0.65rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .severity-critical { background: #ffebe9; color: #cf222e; border: 1px solid #ff4d4d; }
    .severity-high { background: #fff8f0; color: #bc4c00; border: 1px solid #ffa64d; }
    .severity-medium { background: #fffbeb; color: #9a6700; border: 1px solid #ffd24d; }

    /* ── Detail panel ──────────────────────────────────────────── */
    .detail-panel {
        background: #ffffff;
        border: 1px solid #d0d7de;
        border-radius: 10px;
        padding: 1.25rem;
        margin-top: 0.75rem;
        box-shadow: 0 1px 4px rgba(0,0,0,0.05);
    }
    .detail-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #6e7781;
        margin-bottom: 0.15rem;
        font-weight: 600;
    }
    .detail-value {
        font-size: 0.92rem;
        margin-bottom: 0.85rem;
        color: #24292f;
        line-height: 1.5;
    }

    /* ── Export section ────────────────────────────────────────── */
    .export-panel {
        background: #f6f8fa;
        border: 1px solid #d0d7de;
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
    }
    .export-panel h3 {
        color: #24292f;
        margin-bottom: 0.5rem;
    }
    .export-panel p {
        color: #57606a;
        font-size: 0.9rem;
        margin-bottom: 1.5rem;
    }

    /* ── Tabs styling ──────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: #f6f8fa;
        border-radius: 10px;
        padding: 4px;
        border: 1px solid #d0d7de;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        font-size: 0.88rem;
    }
    .stTabs [aria-selected="true"] {
        background: #ffffff !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }

    /* ── Empty state ───────────────────────────────────────────── */
    .empty-state {
        text-align: center;
        padding: 3rem 2rem;
        color: #57606a;
        background: #f6f8fa;
        border-radius: 12px;
        border: 1px dashed #d0d7de;
    }
    .empty-state .empty-icon { font-size: 2.5rem; margin-bottom: 0.75rem; }

    /* ── Sidebar status chip ───────────────────────────────────── */
    .status-chip {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-top: 0.25rem;
    }
    .status-chip.ok { background: #dafbe1; color: #1a7f37; }
    .status-chip.warn { background: #fff8c5; color: #9a6700; }
    .status-chip.danger { background: #ffebe9; color: #cf222e; }
</style>
"""
