from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


PROJECT_DIR = Path(__file__).resolve().parents[1]
DRC_IMAGE = PROJECT_DIR / "drc logo.jpg"


def format_usd(value):
    value = float(value)

    if abs(value) >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"
    if abs(value) >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    if abs(value) >= 1_000:
        return f"${value / 1_000:,.2f}K"
    return f"${value:,.0f}"


def render_minerals(db_values):
    mineral_labels = {
        "Cobalt ores and concentrates (HS 2605)": "Cobalt ores (HS 2605)",
        "Copper ores and concentrates (HS 2603)": "Copper ores (HS 2603)",
        "Gold (HS 7108)": "Gold (HS 7108)",
        "Niobium, tantalum, vanadium ores (includes coltan; HS 261590)": (
            "Coltan-related ores (HS 261590)"
        ),
        "Diamonds (HS 7102)": "Diamonds (HS 7102)",
    }

    mineral_data = db_values.copy()
    mineral_data["Display name"] = (
        mineral_data["mineral"].map(mineral_labels).fillna(mineral_data["mineral"])
    )
    options = sorted(mineral_data["Display name"].dropna().unique())

    if not options:
        st.warning("No mineral export data was found in Supabase.")
        return

    hero_text, hero_image = st.columns([1.4, 1], vertical_alignment="center")
    with hero_text:
        st.caption("DEMOCRATIC REPUBLIC OF THE CONGO")
        st.subheader("Mineral exports, made clearer.")
        st.write("Explore reported mineral products and how their export values change over time.")
    with hero_image:
        if DRC_IMAGE.exists():
            st.image(str(DRC_IMAGE), width=300)

    select_column, metric_column = st.columns([1.5, 1], vertical_alignment="bottom")
    with select_column:
        selected_mineral = st.selectbox("Choose a mineral product", options)

    selected_data = mineral_data[
        mineral_data["Display name"] == selected_mineral
    ].sort_values("year").copy()

    selected_data["Reported value (USD)"] = (
        pd.to_numeric(selected_data["export_value_usd_billions"], errors="coerce")
        * 1_000_000_000
    )
    selected_data["Export value (USD millions)"] = (
        selected_data["Reported value (USD)"] / 1_000_000
    )
    latest = selected_data.iloc[-1]

    with metric_column:
        st.metric(
            f"Latest reported value · {int(latest['year'])}",
            format_usd(latest["Reported value (USD)"]),
            border=True,
        )

    st.caption(
        f"{selected_mineral} · UN Comtrade. A year without a reported row is missing data, not zero."
    )
    st.subheader("Annual export value")
    st.caption("Chart scale: USD millions · Hover over a point to see its value in dollars.")

    complete_years = pd.DataFrame(
        {"year": range(int(selected_data["year"].min()), int(selected_data["year"].max()) + 1)}
    )
    chart_data = complete_years.merge(
        selected_data[["year", "Reported value (USD)", "Export value (USD millions)"]],
        on="year",
        how="left",
    )

    chart = px.line(
        chart_data,
        x="year",
        y="Export value (USD millions)",
        custom_data=["Reported value (USD)"],
        markers=True,
        labels={"year": "Year"},
    )
    chart.update_traces(
        connectgaps=False,
        line={"color": "#42a9e8", "width": 3},
        marker={"color": "#73c9f5", "size": 8},
        hovertemplate=(
            "Year %{x}<br>Export value: $%{customdata[0]:,.0f}<extra></extra>"
        ),
    )
    chart.update_layout(
        height=380,
        xaxis_title="Year",
        yaxis_title="Export value (USD millions)",
        margin={"l": 15, "r": 15, "t": 20, "b": 10},
    )
    chart.update_xaxes(dtick=1)
    chart.update_yaxes(rangemode="tozero")
    st.plotly_chart(chart, width="stretch")

    with st.expander("View reported values and sources"):
        source_data = selected_data[["year", "Reported value (USD)", "source"]].copy()
        source_data["Reported value (USD)"] = source_data["Reported value (USD)"].map(
            lambda value: f"${value:,.0f}"
        )
        source_data = source_data.rename(
            columns={"year": "Year", "Reported value (USD)": "Export value (USD)"}
        )
        st.dataframe(source_data, hide_index=True, width="stretch")
