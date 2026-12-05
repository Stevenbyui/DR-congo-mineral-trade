import plotly.express as px
import streamlit as st

def render_trade(db_values):
    mineral_labels = {
        "Cobalt ores and concentrates (HS 2605)": "Cobalt ores (HS 2605)",
        "Copper ores and concentrates (HS 2603)": "Copper ores (HS 2603)",
        "Gold (HS 7108)": "Gold (HS 7108)",
        "Niobium, tantalum, vanadium ores (includes coltan; HS 261590)": (
            "Coltan-related ores (HS 261590)"),
            "Diamonds (HS 7102)": "Diamonds (HS 7102)"
    
    }
    data = db_values.copy()
    data["Product"] = data["mineral"].map(mineral_labels).fillna(data["mineral"])

    if data.empty:
        st.warning("No export records were found in Supabase.")
        return

    years = sorted(data["year"].dropna().unique())
    year = st.selectbox("Choose a year", years, index=len(years) -1)
    year_data = data[data["year"] == year].copy()

    total = year_data["export_value_usd_billions"].sum()
    st.metric(f"Tracked product exports · {year}", f"${total:.3f}B")

    st.caption(
        "This total adds the available UN Comtrade records for the tracked HS "
        "categories. It does not represent all DRC exports. Missing records "
        "are not treated as zero."
    )

    chart = px.bar(
        year_data.sort_values("export_value_usd_billions"),
        x="export_value_usd_billions",
        y="Product",
        orientation="h",
        labels={
            "export_value_usd_billions": "Export value (USD billions)",
            "Product": "Product category",
        },
    )
    st.plotly_chart(chart, width="stretch")

    st.subheader("Source records")
    st.dataframe(
        year_data[
            ["Product", "year", "export_value_usd_billions", "source"]
        ],
        hide_index=True,
        width="stretch",
    )