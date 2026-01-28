#!/usr/bin/env python3
"""Streamlit dashboard that renders a simple HTML/CSS-driven UI and a Plotly plot.

This app reads a CSV uploaded via the sidebar and generates HTML using a
separate `static/style.css` file for styling. The HTML is embedded using
streamlit.components.v1.html so the layout is fully controlled by the CSS/HTML
file while interactive widgets (upload) remain in Streamlit.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).parent
CSS_PATH = BASE_DIR / "static" / "style.css"


def load_css() -> str:
    if CSS_PATH.exists():
        return CSS_PATH.read_text()
    return ""


def df_to_metrics_html(df: pd.DataFrame) -> str:
    n_rows, n_cols = df.shape
    missing = int(df.isna().sum().sum())
    # small table of dtypes (HTML) for quick reference
    dtypes = df.dtypes.to_frame(name="dtype").to_html(classes="dtype-table")
    metrics = f"""
    <div class="cards">
      <div class="card metrics">
        <div class="metric"><h3>{n_rows}</h3><p>Rows</p></div>
        <div class="metric"><h3>{n_cols}</h3><p>Columns</p></div>
        <div class="metric"><h3>{missing}</h3><p>Missing</p></div>
      </div>
      <div class="card dtype">
        <h4>Data types</h4>
        {dtypes}
      </div>
    </div>
    """
    return metrics


def plot_df(df: pd.DataFrame) -> str:
    # pick the first numeric column (if any) and render a Plotly histogram
    numeric = df.select_dtypes(include="number")
    if numeric.shape[1] == 0:
        return "<div class='card'><p>No numeric columns available to plot.</p></div>"
    col = numeric.columns[0]
    fig = px.histogram(df, x=col, nbins=30, title=f"Distribution of {col}")
    # to_html returns a div we can embed directly
    plot_html = fig.to_html(full_html=False, include_plotlyjs="cdn")
    return f"<div class='card plot'>{plot_html}</div>"


def render_page(css: str, body_html: str) -> str:
    html = f"""
    <!doctype html>
    <html>
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <style>{css}</style>
      </head>
      <body>
        <div class="container">
          <header class="site-header">
            <h1>Classification — Quick Dashboard</h1>
            <p class="subtitle">Upload a CSV (sidebar) to explore data — basic metrics and a plot are shown below.</p>
          </header>
          <main>
            {body_html}
          </main>
          <footer class="site-footer">Generated with Streamlit • Styles in <code>static/style.css</code></footer>
        </div>
      </body>
    </html>
    """
    return html


def main() -> None:
    st.set_page_config(page_title="Classification Dashboard", layout="wide")
    st.title("Classification Dashboard")
    st.markdown("Use the sidebar to upload a CSV and configure the dashboard.")

    uploaded = st.sidebar.file_uploader("Upload CSV", type=["csv"])

    css = load_css()

    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
        except Exception as e:
            st.sidebar.error(f"Failed to load CSV: {e}")
            return

        st.sidebar.success(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")
        st.subheader("Data preview")
        st.dataframe(df.head())

        metrics_html = df_to_metrics_html(df)
        plot_html = plot_df(df)

        body = f"<section class='dashboard'>{metrics_html}{plot_html}</section>"
        page = render_page(css, body)

        components.html(page, height=800, scrolling=True)
    else:
        body = "<div class='card'><p>No file uploaded yet — upload a CSV in the sidebar to begin.</p></div>"
        page = render_page(css, body)
        components.html(page, height=300, scrolling=True)


if __name__ == "__main__":
    main()
