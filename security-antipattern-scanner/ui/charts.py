"""Plotly chart builders for the security dashboard."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from ui.vulnerability_catalog import vulnerability_category

CHART_TEMPLATE = "plotly_white"
SEVERITY_COLORS = {
    "Critical": "#d62728",
    "High": "#ff7f0e",
    "Medium": "#fdd835",
    "Low": "#90caf9",
}


def _apply_chart_style(fig: go.Figure, title: str) -> go.Figure:
    """Apply consistent professional styling to charts."""
    fig.update_layout(
        template=CHART_TEMPLATE,
        title=dict(text=title, font=dict(size=15)),
        margin=dict(l=40, r=40, t=50, b=40),
        font=dict(family="Segoe UI, sans-serif", size=12),
        plot_bgcolor="#fafafa",
        paper_bgcolor="#ffffff",
    )
    return fig


def build_type_chart(df: pd.DataFrame) -> go.Figure:
    """Bar chart of findings grouped by vulnerability type."""
    df_types = df.copy()
    df_types["Type"] = df_types["Vulnerability"].apply(vulnerability_category)
    type_counts = df_types["Type"].value_counts().reset_index()
    type_counts.columns = ["Type", "Count"]

    fig = px.bar(
        type_counts,
        x="Type",
        y="Count",
        color="Count",
        color_continuous_scale=["#ffcdd2", "#b71c1c"],
    )
    fig.update_layout(xaxis_tickangle=-35, showlegend=False, coloraxis_showscale=False)
    return _apply_chart_style(fig, "Findings by Vulnerability Type")


def build_severity_pie(df: pd.DataFrame) -> go.Figure:
    """Pie chart of findings by severity."""
    severity_counts = df["Severity"].value_counts().reset_index()
    severity_counts.columns = ["Severity", "Count"]

    fig = px.pie(
        severity_counts,
        names="Severity",
        values="Count",
        color="Severity",
        color_discrete_map=SEVERITY_COLORS,
        hole=0.35,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    return _apply_chart_style(fig, "Findings by Severity")


def build_top_files_chart(df: pd.DataFrame, top_n: int = 10) -> go.Figure:
    """Horizontal bar chart of files with the most findings."""
    from pathlib import Path

    file_counts = df["File"].value_counts().head(top_n).reset_index()
    file_counts.columns = ["File", "Count"]
    file_counts["File"] = file_counts["File"].apply(
        lambda p: Path(p).name if len(str(p)) > 50 else str(p)
    )

    fig = px.bar(
        file_counts,
        x="Count",
        y="File",
        orientation="h",
        color="Count",
        color_continuous_scale=["#ffe0b2", "#e65100"],
    )
    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False,
    )
    return _apply_chart_style(fig, f"Top {top_n} Files with Most Issues")


def build_severity_per_file_chart(df: pd.DataFrame, top_n: int = 10) -> go.Figure:
    """Stacked bar chart showing severity distribution per file."""
    from pathlib import Path

    top_files = df["File"].value_counts().head(top_n).index.tolist()
    subset = df[df["File"].isin(top_files)].copy()
    subset["ShortFile"] = subset["File"].apply(lambda p: Path(p).name)

    pivot = (
        subset.groupby(["ShortFile", "Severity"])
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        pivot,
        x="ShortFile",
        y="Count",
        color="Severity",
        color_discrete_map=SEVERITY_COLORS,
        barmode="stack",
    )
    fig.update_layout(xaxis_tickangle=-35)
    return _apply_chart_style(fig, "Severity Distribution per File")


def render_all_charts(df: pd.DataFrame) -> None:
    """Render all dashboard charts in a Streamlit layout."""
    import streamlit as st

    if df.empty:
        st.info("No findings to chart.")
        return

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(build_type_chart(df), use_container_width=True)
    with col2:
        st.plotly_chart(build_severity_pie(df), use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(build_top_files_chart(df), use_container_width=True)
    with col4:
        st.plotly_chart(build_severity_per_file_chart(df), use_container_width=True)
