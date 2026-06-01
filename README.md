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