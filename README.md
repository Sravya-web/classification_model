# Classification Dashboard

Small Streamlit dashboard that renders HTML/CSS from `static/style.css` and accepts a CSV upload.

Requirements
- Python 3.8+
- streamlit, pandas, plotly

Install dependencies (recommended inside a virtualenv):
```bash
python3 -m venv venv
source venv/bin/activate
pip install streamlit pandas plotly
```

Run the app:
```bash
streamlit run dashboard.py
```

Files
- `dashboard.py` — Streamlit app that embeds custom HTML + CSS
- `static/style.css` — Styles used by the embedded HTML

Notes
- The app embeds Plotly using its CDN. If you need an offline plotly bundle, adjust the `fig.to_html` call.
