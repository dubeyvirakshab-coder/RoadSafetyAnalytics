
import streamlit as st
import pandas as pd
import plotly.express as px

from database import load_injury_data

st.set_page_config(
    page_title="Road Safety Analytics",
    page_icon="🚦",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}
div[data-testid="stMetric"] {
    background-color: #1c2333;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🚦 Road Safety Analytics")
st.subheader("Rural Road Injury Analysis in India")
st.caption("Historical Data | 2006–2016")
st.divider()

# Load MySQL data
try:
    df = load_injury_data()
except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()

df["injured_persons"] = pd.to_numeric(
    df["injured_persons"], errors="coerce"
)

# Sidebar
st.sidebar.title("Dashboard Filters")

years = sorted(df["year"].unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    years,
    index=len(years) - 1
)
all_states = sorted(df["state_ut"].unique())

selected_states = st.sidebar.multiselect(
    "Select States / UTs",
    all_states,
    default=all_states
)

# Selected year data 
year_df = df[
    (df["year"] == selected_year) &
    (df["state_ut"].isin(selected_states))
].copy()
year_df = year_df.dropna(subset=["injured_persons"])

# KPI calculations
total_injuries = year_df["injured_persons"].sum()

highest_state = (
    year_df.loc[
        year_df["injured_persons"].idxmax(), "state_ut"
    ]
    if not year_df.empty else "N/A"
)

average_injuries = (
    year_df["injured_persons"].mean()
    if not year_df.empty else 0
)

# KPI cards
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Injuries",
    f"{total_injuries:,.0f}"
)

col2.metric(
    "Highest Injury State",
    highest_state
)

col3.metric(
    "Average Injuries",
    f"{average_injuries:,.0f}"
)

st.divider()

# Yearly trend
st.subheader("📈 Yearly Injury Trend")

yearly_df = (
    df.groupby("year", as_index=False)["injured_persons"]
    .sum()
)

fig_trend = px.line(
    yearly_df,
    x="year",
    y="injured_persons",
    markers=True,
    title="Rural Injuries Across India (2006–2016)"
)

fig_trend.update_layout(
    template="plotly_dark",
    xaxis_title="Year",
    yaxis_title="Number of Injured Persons"
)

st.plotly_chart(fig_trend, use_container_width=True)

# Top 10 states
st.subheader(f"🏆 Top 10 States — {selected_year}")

top_states = year_df.nlargest(10, "injured_persons")

fig_top = px.bar(
    top_states.sort_values("injured_persons"),
    x="injured_persons",
    y="state_ut",
    orientation="h",
    title=f"Top 10 States by Rural Injuries in {selected_year}",
    text="injured_persons"
)

fig_top.update_layout(
    template="plotly_dark",
    xaxis_title="Injured Persons",
    yaxis_title="State / UT"
)

st.plotly_chart(fig_top, use_container_width=True)

# Data table
st.subheader("📋 State-wise Injury Records")

st.dataframe(
    year_df.sort_values(
        "injured_persons", ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Source: Rural Persons Injured dataset, 2006–2016. "
    "Historical aggregated data, not individual crash records."
)
