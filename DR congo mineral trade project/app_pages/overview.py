import pandas as pd
import plotly.express as px
import streamlit as st

def render_overview(
    db_values,
    trade_total_display,
    gdp_display,
    gdp_source,
    mining_share_display,
    mining_share_source,
):
    exports_2024 = db_values.loc[
        db_values["year"] == 2024,
        "export_value_usd_billions",
    ]
    selected_exports_2024 = exports_2024.sum()

    metric_specs = [
        (
            "Selected product exports · 2024",
            f"${selected_exports_2024:.2f}B",
            "Sum of five tracked HS categories",
            False,
        ),
    (
        "Total goods trade value · 2024",
        trade_total_display,
        "UN Comtrade · goods exports + imports",
        False,
    ),
        (
            "GDP · 2024",
            gdp_display,
            gdp_source,
            False,
        ),
        (
            "Mineral sector share of GDP · 2024",
            mining_share_display,
            mining_share_source,
            False,
        ),
    ]

    cols = st.columns(4)
    for col, (label, value, note, show_delta) in zip(cols, metric_specs):
        with col:
            st.metric(label, value, note if show_delta else None, border=True)
            if not show_delta:
                st.caption(note)

    with st.sidebar:
        st.markdown("### Filters")

        selected_minerals = st.multiselect(
            "Minerals",
            [
                "Cobalt ores (HS 2605)",
                "Copper ores (HS 2603)",
                "Gold (HS 7108)",
                "Coltan-related ores (HS 261590)",
                "Diamonds (HS 7102)",
            ],
            default=[
                "Cobalt ores (HS 2605)",
                "Copper ores (HS 2603)",
                "Gold (HS 7108)",
                "Coltan-related ores (HS 261590)",
                "Diamonds (HS 7102)",
            ],
        )
        st.image(r"C:\Users\TechCharities\Downloads\drc logo.jpg", width=120)
    
        selected_years = st.slider(
            "Trend chart years",
            min_value=2020,
            max_value=2024,
            value=(2020, 2024),
        )

    mineral_labels = {
        "Cobalt ores and concentrates (HS 2605)": "Cobalt ores (HS 2605)",
        "Copper ores and concentrates (HS 2603)": "Copper ores (HS 2603)",
        "Gold (HS 7108)": "Gold (HS 7108)",
        "Niobium, tantalum, vanadium ores (includes coltan; HS 261590)": "Coltan-related ores (HS 261590)",
        "Diamonds (HS 7102)": "Diamonds (HS 7102)",
    }

    export_values = db_values[db_values["year"] == 2024].copy()
    export_values["Mineral"] = export_values["mineral"].map(mineral_labels)
    export_values = export_values.rename(
        columns={"export_value_usd_billions": "Export value (USD billions)"}
    )

    def format_value(value):
        value = float(value)
        if value >= 1:
            return f"${value:.2f}B"
        if value >= 0.001:
            return f"${value * 1000:.2f}M"
        return f"${value * 1_000_000_000:,.0f}"

    export_values["Value label"] = export_values[
        "Export value (USD billions)"
    ].apply(format_value)  

    trend_values = db_values.copy()
    trend_values["Mineral"] = trend_values["mineral"].map(mineral_labels)
    trend_values["Year"] = trend_values["year"]
    trend_values["Export value (USD billions)"] = trend_values[
        "export_value_usd_billions"
    ]
    trend_values = trend_values[
        ["Mineral", "Year", "Export value (USD billions)"]
    ]


    chart_left, chart_right = st.columns([1, 1])
    with chart_left:
        with st.container(border=True):
            st.subheader("Selected mineral product exports")
            st.caption("UN Comtrade · USD billions · 2024 · HS codes shown in labels")
            export_fig = px.bar(
                export_values.sort_values("Export value (USD billions)"),
                x="Export value (USD billions)",
                y="Mineral",
                orientation="h", 
                text="Value label",
                color="Mineral",
                color_discrete_sequence=["#1696e5", "#dd7447", "#a073dc", "#e8bd48", "#21b8b0", "#9ba8b5", "#61758a"],
            )
            
            export_fig.update_traces(texttemplate="%{text}", textposition="outside", cliponaxis=False)
            export_fig.update_layout(
                height=360,
                showlegend=False,
                xaxis_title=None,
                yaxis_title=None,
                xaxis=dict(showgrid=False, showticklabels=False),
                margin=dict(l=5, r=35, t=10, b=5),
            )
            st.plotly_chart(export_fig, width="stretch")

    with chart_right:
        with st.container(border=True):
            st.subheader("Mineral export trends")
            st.caption("USD billions · 2020–2024")
            trend_fig = px.line(
                trend_values,
                x="Year",
                y="Export value (USD billions)",
                color="Mineral",
                markers=True,
                color_discrete_map={
                    "Cobalt": "#1696e5", "Copper": "#dd7447", "Gold": "#e8bd48",
                    "Coltan": "#a073dc", "Diamonds": "#21b8b0",
                },
            )
            trend_fig.update_layout(
                height=360,
                xaxis_title=None,
                yaxis_title=None,
                legend_title=None,
                margin=dict(l=5, r=5, t=10, b=5),
            )
            trend_fig.update_xaxes(dtick=1, showgrid=False)
            trend_fig.update_yaxes(rangemode="tozero", gridcolor="#1d3448")

            filtered_trends = trend_values[
                trend_values["Mineral"].isin(selected_minerals)
                & trend_values["Year"].between(selected_years[0], selected_years[1])
            ]

            trend_flig = px.line(
                filtered_trends,
                x="Year",
                y="Export value (USD billions)",
                color="Mineral",
                markers=True,
            )
            st.plotly_chart(trend_fig, width="stretch")