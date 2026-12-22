<div align="center">

# 📡 Mozambique Telecom Dashboard

### *Interactive Analytics for Mobile, Spectrum & Regional Connectivity*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:1a1a2e,100:2196F3&height=140&section=header&text=MZ%20Telecom%20Dashboard&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38" />

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![Folium](https://img.shields.io/badge/Folium-77B829?style=for-the-badge&logo=leaflet&logoColor=white)](https://python-visualization.github.io/folium/)
[![Live Demo](https://img.shields.io/badge/🌐_Live_Demo-Click_Here-FF4B4B?style=for-the-badge)](https://mz-telecom-dashboard.streamlit.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

**🌐 [Live Demo](#-live-demo)** · **📊 [Features](#-features)** · **🚀 [Run Locally](#-getting-started)** · **📚 [Data Sources](#-data-sources--methodology)**

</div>

---

## 🎯 Overview

An **interactive Streamlit dashboard** analysing the **Mozambican telecommunications landscape** — from mobile penetration evolution to operator dynamics and regional benchmarking across the **SADC (Southern African Development Community)**.

This project sits at the intersection of two domains:

- 📊 **Data Analytics** — turning raw indicators into actionable insights
- 📡 **Telecom Regulation** — applying real-world expertise from working at **INCM** (Mozambique's Communications Regulator)

> 🎯 **Mission**: Make telecom data **understandable, comparable, and action-ready** for regulators, operators, researchers, and citizens.

---

**🌐 [Live Demo](https://mz-telecom-dashboard.streamlit.app)**

**[Try the dashboard now →](https://mz-telecom-dashboard.streamlit.app)**

> 💡 No installation required — runs in your browser.

---

## ✨ Features

### 📊 Real-time KPI Cards
Mobile penetration, internet users, smartphone adoption, and subscriber growth — all updated based on sidebar filters.

### 📈 Temporal Evolution
Multi-line chart showing how mobile, internet, and smartphone penetration evolved from **2010 to 2023**.

### 🏢 Operator Landscape
- **Market share** (interactive donut chart)
- **4G coverage** comparison (horizontal bar chart)
- Detailed operator table (Vodacom, Tmcel, Movitel) with ARPU, parent company, and tech metrics

### 🗺️ Interactive SADC Map
- **14 Southern African countries** mapped with Folium
- **Colour-coded** by user-selected metric (Internet, Mobile, 4G, GDP, etc.)
- **Circle size** proportional to population
- 🇲🇿 **Mozambique highlighted** with red border
- **Click any country** for detailed popup with all indicators

### 🌍 Regional Benchmarking
Horizontal ranking of all SADC countries with Mozambique visually highlighted, plus contextual insights.

### 🎛️ Interactive Filters
- Year range slider (2010 → 2023)
- Multi-select for operators
- Map metric selector (5 different colourings)

---

## 📸 Screenshots

> *Add screenshots here after deploy*

`📁 screenshots/`
- `01-overview.png` — KPI cards + sidebar
- `02-evolution.png` — Temporal chart
- `03-operators.png` — Pie + bar + table
- `04-map.png` — Interactive SADC map
- `05-benchmark.png` — Regional ranking

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **pip** package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/The-Special-One1/mz-telecom-dashboard.git
cd mz-telecom-dashboard

# (Recommended) Create a virtual environment
python -m venv .venv

# Activate it
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

---

## 🗺️ Map basemap & CARTO API key

**What happened:** `tiles="CartoDB positron"` used to work without a key, but
CARTO now requires an API key for its raster basemaps and serves
*"API KEY REQUIRED"* watermark tiles without one.

**How the code handles it now** (`get_carto_api_key()` in `app.py`):

| Situation | Basemap used |
|---|---|
| `CARTO_API_KEY` configured | CARTO **Positron** (`light_all` tiles + `?key=...`) |
| No key / placeholder value | **OpenStreetMap** fallback (no key needed) — the map never breaks |

### Step 1 — Get a free key (onde achar / where to find it)

1. Open **<https://carto.com/basemaps/apikey>**
2. Enter your e-mail address (no account, no card).
3. The key **arrives by e-mail within a minute** — copy it exactly as issued
   (do not change upper/lower case).
4. Free allowance: up to **5M requests/month** for non-commercial use
   (personal, research, teaching, non-profit), **1M/month** commercial.
   From the CARTO dashboard link in that e-mail you can view usage per key
   and restrict the key to your websites.

### Step 2 — Insert the key (onde inserir / where to put it)

> ⚠️ **Never** paste the real key into `app.py`, commit it to GitHub, or send
> it in chat. It goes only in Streamlit **Secrets** (cloud) or in the local
> `.streamlit/secrets.toml` file (already in `.gitignore`).

**Option A — Streamlit Cloud (the published site):**

1. Go to <https://share.streamlit.io> (your workspace) — or open the running
   app and click **Manage app** (bottom-right).
2. Click the **⋮ overflow icon next to the app → Settings**.
3. Open the **Secrets** tab and paste exactly this line (with your key):

   ```toml
   CARTO_API_KEY = "a-tua-chave-real-aqui"
   ```

4. Click **Save**. The app reboots with the new secret.

**Option B — Running locally on your computer:**

```bash
# macOS/Linux — PowerShell on Windows:  copy .streamlit\secrets.toml.example .streamlit\secrets.toml
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Then edit `.streamlit/secrets.toml`, replace `COLA_AQUI_A_TUA_CHAVE` with
your real key, and run `streamlit run app.py`.

**Option C — Environment variable** (alternative to Secrets):

```bash
export CARTO_API_KEY="a-tua-chave-real-aqui"   # Windows PowerShell: $env:CARTO_API_KEY="..."
streamlit run app.py
```

### Step 3 — Reboot and verify

1. After saving the secret, reboot if needed: app **⋮ → Reboot app**
   (Streamlit Cloud), then hard-refresh the browser with **Ctrl+F5**
   (old watermark tiles may be cached).
2. On the map you should now see the light-grey Positron background with
   streets/coastline and the attribution *© OpenStreetMap contributors © CARTO*.
3. If you still see *"API KEY REQUIRED"*: the key is missing, incomplete, or
   mistyped — copy it again exactly as received in the CARTO e-mail.
   (With **no** key at all you get the colourful OpenStreetMap instead,
   never the watermark.)