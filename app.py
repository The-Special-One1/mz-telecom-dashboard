"""
Mozambique Telecom Dashboard
============================

Interactive dashboard analysing the Mozambican telecommunications landscape:
penetration, operators, technologies, and regional benchmarking.

Author: Santo António Arcanjo
Stack:  Streamlit · Pandas · Plotly · Folium
"""

import os
from pathlib import Path
from urllib.parse import quote

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="Mozambique Telecom Dashboard",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# CARTO API KEY (optional — enables the light Positron basemap)
# ============================================================
# CARTO raster basemaps (Positron/Dark Matter/Voyager) now require a free
# API key: without "?key=..." every tile is an "API KEY REQUIRED" watermark.
#
# WHERE TO GET A KEY (free, no account/card, arrives by e-mail):
#     https://carto.com/basemaps/apikey
#
# WHERE TO INSERT IT (never write the real key in app.py / GitHub / chat):
#     1. Streamlit Cloud : share.streamlit.io -> ⋮ next to the app ->
#                          Settings -> "Secrets" tab -> paste the line below -> Save
#     2. Locally         : copy .streamlit/secrets.toml.example to
#                          .streamlit/secrets.toml and replace the placeholder
#     3. Environment var : CARTO_API_KEY=...   (read as fallback)
#
#         CARTO_API_KEY = "cola-aqui-a-tua-chave"
#
# Without a (valid) key the map falls back to OpenStreetMap, which needs
# no key, so it never breaks again.
_PLACEHOLDER_KEYS = {
    "",
    "YOUR_KEY",
    "YOUR_API_KEY",
    "SUA_CHAVE_AQUI",
    "A_TUA_CHAVE_AQUI",
    "COLA_AQUI_A_TUA_CHAVE",
}


def get_carto_api_key() -> str:
    """Return the configured CARTO basemap key, or "" if not configured.

    Lookup order: Streamlit secrets first, then the CARTO_API_KEY
    environment variable. Placeholder/example values are treated as
    "not configured". This never raises, even when no secrets file
    exists (local runs outside Streamlit Cloud).
    """
    candidates = []

    try:
        if "CARTO_API_KEY" in st.secrets:
            candidates.append(st.secrets["CARTO_API_KEY"])
    except Exception:
        pass  # no secrets file configured — that is fine

    candidates.append(os.environ.get("CARTO_API_KEY", ""))

    for raw in candidates:
        if raw is None:
            continue
        key = str(raw).strip().strip('"').strip("'")
        if key and key.upper() not in _PLACEHOLDER_KEYS and not key.upper().startswith("COLA_"):
            return key
    return ""


# ============================================================
# DATA LOADING (cached for performance)
# ============================================================
DATA_DIR = Path(__file__).parent / "data"


@st.cache_data
def load_overview():
    """Load Mozambique annual telecom indicators (2010-2023)."""
    return pd.read_csv(DATA_DIR / "mz_telecom_overview.csv")


@st.cache_data
def load_operators():
    """Load operator comparison data."""
    return pd.read_csv(DATA_DIR / "mz_operators.csv")


@st.cache_data
def load_sadc():
    """Load SADC regional comparison data."""
    return pd.read_csv(DATA_DIR / "sadc_comparison.csv")


df_overview = load_overview()
df_operators = load_operators()
df_sadc = load_sadc()

# ============================================================
# SIDEBAR
# ============================================================
st.sidebar.title("📡 Filters & Controls")
st.sidebar.markdown("---")

# Year range filter
year_min, year_max = int(df_overview["year"].min()), int(df_overview["year"].max())
year_range = st.sidebar.slider(
    "Year range",
    min_value=year_min,
    max_value=year_max,
    value=(year_min, year_max),
    step=1,
)

# Operator multi-select
operators_selected = st.sidebar.multiselect(
    "Operators",
    options=df_operators["operator"].tolist(),
    default=df_operators["operator"].tolist(),
)

# Map metric selector
st.sidebar.markdown("---")
st.sidebar.subheader("🗺️ Map Settings")
map_metric = st.sidebar.selectbox(
    "Colour map by:",
    options=[
        "internet_penetration_pct",
        "mobile_penetration_pct",
        "smartphone_pct",
        "coverage_4g_pct",
        "gdp_per_capita_usd",
    ],
    format_func=lambda x: {
        "internet_penetration_pct": "🌐 Internet Penetration",
        "mobile_penetration_pct": "📱 Mobile Penetration",
        "smartphone_pct": "📲 Smartphone Adoption",
        "coverage_4g_pct": "📡 4G Coverage",
        "gdp_per_capita_usd": "💰 GDP per Capita",
    }[x],
    index=0,
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    **About this dashboard**
    Built to showcase the intersection of
    **data analytics** and **telecom regulation**
    in the Mozambican context.

    📍 Maputo, Mozambique 🇲🇿
    """
)

# Filter data based on sidebar selections
df_overview_filtered = df_overview[
    (df_overview["year"] >= year_range[0]) & (df_overview["year"] <= year_range[1])
]
df_operators_filtered = df_operators[df_operators["operator"].isin(operators_selected)]

# ============================================================
# HEADER
# ============================================================
st.title("📡 Mozambique Telecom Dashboard")
st.markdown(
    """
    *An interactive exploration of mobile penetration, operator dynamics,
    and regional benchmarking across Southern Africa (SADC).*
    """
)
st.markdown("---")

# ============================================================
# KPI CARDS
# ============================================================
latest = df_overview.iloc[-1]
earliest = df_overview.iloc[0]

growth_mobile = ((latest["mobile_subscriptions_millions"] - earliest["mobile_subscriptions_millions"])
                 / earliest["mobile_subscriptions_millions"] * 100)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="📱 Mobile Penetration (2023)",
        value=f"{latest['mobile_penetration_pct']:.1f}%",
        delta=f"+{latest['mobile_penetration_pct'] - earliest['mobile_penetration_pct']:.1f}pp vs 2010",
    )

with col2:
    st.metric(
        label="🌐 Internet Users",
        value=f"{latest['internet_users_millions']:.1f}M",
        delta=f"+{(latest['internet_users_millions'] - earliest['internet_users_millions']):.1f}M vs 2010",
    )

with col3:
    st.metric(
        label="📲 Smartphone Adoption",
        value=f"{latest['smartphone_pct']:.1f}%",
        delta=f"+{latest['smartphone_pct'] - earliest['smartphone_pct']:.1f}pp",
    )

with col4:
    st.metric(
        label="📈 Subscriber Growth",
        value=f"{growth_mobile:.0f}%",
        delta="2010 → 2023",
    )

st.markdown("---")

# ============================================================
# CHART 1: Evolution of mobile & internet penetration
# ============================================================
st.subheader("📈 Mobile vs Internet Penetration Over Time")

fig_evolution = go.Figure()

fig_evolution.add_trace(go.Scatter(
    x=df_overview_filtered["year"],
    y=df_overview_filtered["mobile_penetration_pct"],
    mode="lines+markers",
    name="Mobile Penetration",
    line=dict(color="#2196F3", width=3),
    marker=dict(size=8),
))

fig_evolution.add_trace(go.Scatter(
    x=df_overview_filtered["year"],
    y=df_overview_filtered["internet_penetration_pct"],
    mode="lines+markers",
    name="Internet Penetration",
    line=dict(color="#E63946", width=3),
    marker=dict(size=8),
))

fig_evolution.add_trace(go.Scatter(
    x=df_overview_filtered["year"],
    y=df_overview_filtered["smartphone_pct"],
    mode="lines+markers",
    name="Smartphone Adoption",
    line=dict(color="#06A77D", width=3),
    marker=dict(size=8),
))

fig_evolution.update_layout(
    xaxis_title="Year",
    yaxis_title="Penetration (%)",
    hovermode="x unified",
    template="plotly_white",
    height=450,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)

st.plotly_chart(fig_evolution, use_container_width=True)

with st.expander("💡 Key insight"):
    st.markdown(
        """
        Mobile penetration grew **from 29.6% in 2010 to 82.5% in 2023** — almost tripling.
        However, **internet adoption lags significantly** (only 33.8%), revealing a
        critical gap: **most Mozambicans own a phone but don't have meaningful internet access**.
        This is the central challenge of digital inclusion in Mozambique.
        """
    )

st.markdown("---")

# ============================================================
# CHART 2: Operator comparison
# ============================================================
st.subheader("🏢 Operator Landscape")

col_left, col_right = st.columns([1, 1])

with col_left:
    # Market share pie chart
    fig_pie = px.pie(
        df_operators_filtered,
        names="operator",
        values="market_share_pct",
        title="Market Share (%)",
        color_discrete_sequence=["#2196F3", "#E63946", "#06A77D"],
        hole=0.4,
    )
    fig_pie.update_traces(textposition="inside", textinfo="percent+label")
    fig_pie.update_layout(height=400, showlegend=True)
    st.plotly_chart(fig_pie, use_container_width=True)

with col_right:
    # 4G coverage bar chart
    fig_bar = px.bar(
        df_operators_filtered.sort_values("coverage_4g_pct", ascending=True),
        x="coverage_4g_pct",
        y="operator",
        orientation="h",
        title="4G Coverage (%)",
        color="coverage_4g_pct",
        color_continuous_scale="Blues",
        text="coverage_4g_pct",
    )
    fig_bar.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig_bar.update_layout(height=400, xaxis_title="Coverage (%)", yaxis_title="")
    st.plotly_chart(fig_bar, use_container_width=True)

# Operator detail table
st.markdown("**📋 Operator Details**")
st.dataframe(
    df_operators_filtered[[
        "operator", "founded_year", "market_share_pct", "subscribers_millions",
        "coverage_4g_pct", "coverage_5g_pct", "arpu_usd", "parent_company"
    ]].rename(columns={
        "operator": "Operator",
        "founded_year": "Founded",
        "market_share_pct": "Market Share (%)",
        "subscribers_millions": "Subscribers (M)",
        "coverage_4g_pct": "4G Coverage (%)",
        "coverage_5g_pct": "5G Coverage (%)",
        "arpu_usd": "ARPU (USD)",
        "parent_company": "Parent Company",
    }),
    use_container_width=True,
    hide_index=True,
)

st.markdown("---")

# ============================================================
# CHART 3: SADC Interactive Map
# ============================================================
st.subheader("🗺️ Interactive Map — SADC Telecom Landscape")
st.caption("Click on each country marker to see detailed indicators. Circle size = population.")

# Determine min/max for colour scaling
metric_min = df_sadc[map_metric].min()
metric_max = df_sadc[map_metric].max()

# Pretty metric label
metric_labels = {
    "internet_penetration_pct": "Internet Penetration (%)",
    "mobile_penetration_pct": "Mobile Penetration (%)",
    "smartphone_pct": "Smartphone Adoption (%)",
    "coverage_4g_pct": "4G Coverage (%)",
    "gdp_per_capita_usd": "GDP per Capita (USD)",
}
current_label = metric_labels[map_metric]


def get_color(value, vmin, vmax):
    """Return a colour from red (low) to green (high) based on value."""
    if vmax == vmin:
        ratio = 0.5
    else:
        ratio = (value - vmin) / (vmax - vmin)
    # Red -> Yellow -> Green gradient
    if ratio < 0.5:
        r = 255
        g = int(255 * (ratio * 2))
    else:
        r = int(255 * (1 - (ratio - 0.5) * 2))
        g = 255
    return f"#{r:02x}{g:02x}40"


# Create base map centred on Southern Africa
# "CartoDB positron" used to work without a key, but CARTO now serves
# "API KEY REQUIRED" placeholder tiles unless the tile URL carries
# "?key=<your key>". With a key configured (see get_carto_api_key above)
# we use the light Positron style (light_all) again; without one we fall
# back to OpenStreetMap, which needs no key.
carto_api_key = get_carto_api_key()

if carto_api_key:
    carto_tiles_url = (
        "https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png"
        f"?key={quote(carto_api_key, safe='')}"
    )
    m = folium.Map(
        location=[-15.0, 27.0],
        zoom_start=4,
        tiles=carto_tiles_url,
        attr=(
            '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> '
            'contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
        ),
        max_zoom=20,
    )
    basemap_label = "CARTO Positron (via CARTO_API_KEY secret)"
else:
    m = folium.Map(
        location=[-15.0, 27.0],
        zoom_start=4,
        tiles="OpenStreetMap",
    )
    basemap_label = "OpenStreetMap (no-key fallback)"

# Add a circle marker for each country
for _, row in df_sadc.iterrows():
    color = get_color(row[map_metric], metric_min, metric_max)
    radius = max(5, min(30, row["population_millions"] * 0.5))
    is_mozambique = row["country"] == "Mozambique"

    popup_html = f"""
    <div style='font-family: Arial; min-width: 200px;'>
        <h4 style='margin: 0; color: #1a1a2e;'>{row['country']} {'🇲🇿' if is_mozambique else ''}</h4>
        <hr style='margin: 4px 0;'>
        <p style='margin: 2px 0;'><b>Population:</b> {row['population_millions']:.1f}M</p>
        <p style='margin: 2px 0;'><b>📱 Mobile:</b> {row['mobile_penetration_pct']:.1f}%</p>
        <p style='margin: 2px 0;'><b>🌐 Internet:</b> {row['internet_penetration_pct']:.1f}%</p>
        <p style='margin: 2px 0;'><b>📲 Smartphone:</b> {row['smartphone_pct']:.1f}%</p>
        <p style='margin: 2px 0;'><b>📡 4G Coverage:</b> {row['coverage_4g_pct']:.1f}%</p>
        <p style='margin: 2px 0;'><b>💰 GDP/capita:</b> ${row['gdp_per_capita_usd']:,}</p>
    </div>
    """

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=radius,
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=f"{row['country']} — {row[map_metric]:,.1f}",
        color="#E63946" if is_mozambique else "#333333",
        weight=3 if is_mozambique else 1,
        fill=True,
        fill_color=color,
        fill_opacity=0.75,
    ).add_to(m)

# Render the map in Streamlit
st_folium(m, width=None, height=500, returned_objects=[])

st.caption(f"📊 Colour scale: **{current_label}** — Red (low) → Yellow → Green (high). 🇲🇿 Mozambique highlighted with red border. 🗺️ Basemap: **{basemap_label}**.")
if not carto_api_key:
    st.caption(
        "💡 To use the light CARTO Positron basemap instead, get a free key at "
        "**carto.com/basemaps/apikey** and save it as `CARTO_API_KEY` in the "
        "Streamlit **Secrets** (app ⋮ → Settings → Secrets) — see README. "
        "Until then, OpenStreetMap (no key needed) is used."
    )

st.markdown("---")

# ============================================================
# CHART 4: SADC regional benchmark (bar chart)
# ============================================================
st.subheader("🌍 SADC Regional Benchmark")

# Highlight Mozambique
df_sadc_sorted = df_sadc.sort_values("internet_penetration_pct", ascending=True)
colors = ["#E63946" if c == "Mozambique" else "#94A3B8" for c in df_sadc_sorted["country"]]

fig_sadc = go.Figure(go.Bar(
    x=df_sadc_sorted["internet_penetration_pct"],
    y=df_sadc_sorted["country"],
    orientation="h",
    marker_color=colors,
    text=df_sadc_sorted["internet_penetration_pct"].round(1),
    texttemplate="%{text}%",
    textposition="outside",
))

fig_sadc.update_layout(
    title="Internet Penetration across SADC (Mozambique highlighted)",
    xaxis_title="Internet Penetration (%)",
    yaxis_title="",
    height=500,
    template="plotly_white",
)

st.plotly_chart(fig_sadc, use_container_width=True)

with st.expander("💡 Regional context"):
    mz_rank = df_sadc.sort_values("internet_penetration_pct", ascending=False).reset_index(drop=True)
    mz_position = mz_rank[mz_rank["country"] == "Mozambique"].index[0] + 1
    st.markdown(
        f"""
        Mozambique ranks **#{mz_position} of {len(df_sadc)}** in the SADC region for internet
        penetration. While ahead of countries like Madagascar and DR Congo, there is significant
        ground to cover compared to leaders like **Mauritius (73%)** and **South Africa (72.3%)**.
        """
    )

st.markdown("---")

# ============================================================
# FOOTER
# ============================================================
st.markdown(
    """
    <div style='text-align: center; color: #888; padding: 20px;'>
        Built with ❤️ in Maputo · Data sources: ITU, GSMA Intelligence, INCM, World Bank
        <br>
        <b>Santo António Arcanjo</b> · Data Analyst | Spectrum Management
    </div>
    """,
    unsafe_allow_html=True,
)