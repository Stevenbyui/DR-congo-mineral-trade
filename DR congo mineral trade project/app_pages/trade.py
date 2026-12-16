from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from app_pages.minerals import render_minerals


APP_DIR = Path(__file__).resolve().parents[1]
PARTNER_DATA_PATH = APP_DIR / "trade_partners_2023.csv"
PRODUCT_DATA_PATH = APP_DIR / "drc_exports_by_product_2023.csv"
MINERAL_DATA_PATH = APP_DIR / "mineral_exports.csv"


def _format_billions(value_millions: float) -> str:
    return f"${value_millions / 1000:,.2f}B"


def _make_partner_chart(data: pd.DataFrame, flow: str):
    flow_data = data[data["flow"] == flow].sort_values("value_usd_millions")
    chart = px.bar(
        flow_data,
        x="value_usd_millions",
        y="partner",
        orientation="h",
        text="share_percent",
        custom_data=["share_percent"],
        labels={
            "value_usd_millions": "Trade value (USD millions)",
            "partner": "Reported partner / market",
            "share_percent": "Share of total (%)",
        },
        color_discrete_sequence=["#d7a36d" if flow == "Exports" else "#86b9c2"],
    )
    chart.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside",
        hovertemplate=(
            "%{y}<br>Value: $%{x:,.1f} million"
            "<br>Share: %{customdata[0]:.1f}%<extra></extra>"
        ),
        cliponaxis=False,
    )
    chart.update_layout(
        height=max(360, 34 * len(flow_data)),
        margin={"l": 12, "r": 56, "t": 12, "b": 12},
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#fffaf6"},
        xaxis={"gridcolor": "rgba(255,255,255,0.15)"},
        yaxis={"title": "", "gridcolor": "rgba(255,255,255,0.08)"},
    )
    return chart, flow_data


def render_trade() -> None:
    st.caption("TRADE · PARTNERS · MINERAL EXPORTS")
    st.title("DRC trade and exports")
    st.write(
        "Explore who trades with the DRC, what the country reports importing and exporting, "
        "and how selected mineral export values changed over time."
    )

    partners = pd.read_csv(PARTNER_DATA_PATH)
    products = pd.read_csv(PRODUCT_DATA_PATH)
    partner_exports = partners[partners["flow"] == "Exports"]
    partner_imports = partners[partners["flow"] == "Imports"]
    total_exports = partner_exports["value_usd_millions"].sum()
    total_imports = partner_imports["value_usd_millions"].sum()
    net_balance = total_exports - total_imports

    metric_columns = st.columns(3)
    metric_columns[0].metric("Reported goods exports · 2023", _format_billions(total_exports))
    metric_columns[1].metric("Reported goods imports · 2023", _format_billions(total_imports))
    metric_columns[2].metric("Goods trade balance · 2023", _format_billions(net_balance))
    st.caption(
        "Partner totals are all-goods trade values for 2023, in current US dollars. "
        "They identify the reported trade partner, not the full shipping route."
    )

    partner_tab, products_tab = st.tabs(["Trade partners", "What the DRC exports"])
    with partner_tab:
        flow = st.radio(
            "Choose a trade flow",
            ["Exports", "Imports"],
            horizontal=True,
            key="partner_trade_flow",
        )
        chart, flow_data = _make_partner_chart(partners, flow)
        st.plotly_chart(chart, width="stretch")
        table = flow_data[["partner", "value_usd_millions", "share_percent"]].copy()
        table["value_usd_millions"] = table["value_usd_millions"].map(
            lambda value: f"${value:,.1f}M"
        )
        table["share_percent"] = table["share_percent"].map(lambda value: f"{value:.1f}%")
        table = table.rename(
            columns={
                "partner": "Reported partner / market",
                "value_usd_millions": "Trade value",
                "share_percent": "Share",
            }
        )
        st.dataframe(table, hide_index=True, width="stretch")
        st.caption(
            "Some entries are statistical partner groups (such as the European Union or Rest of the World), "
            "not individual countries."
        )

    with products_tab:
        product_chart = px.bar(
            products.sort_values("value_usd_millions"),
            x="value_usd_millions",
            y="product",
            orientation="h",
            custom_data=["share_percent", "hs_code"],
            labels={
                "value_usd_millions": "Export value (USD millions)",
                "product": "Reported product category",
            },
            color_discrete_sequence=["#d7a36d"],
        )
        product_chart.update_traces(
            hovertemplate=(
                "%{y}<br>Value: $%{x:,.1f} million"
                "<br>Share: %{customdata[0]:.1f}%"
                "<br>HS code: %{customdata[1]}<extra></extra>"
            )
        )
        product_chart.update_layout(
            height=440,
            margin={"l": 12, "r": 20, "t": 12, "b": 12},
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": "#fffaf6"},
            xaxis={"gridcolor": "rgba(255,255,255,0.15)"},
            yaxis={"title": ""},
        )
        st.plotly_chart(product_chart, width="stretch")
        st.caption(
            "This is the DRC's overall export mix; it is not a product-by-destination breakdown. "
            "The values use the WTO profile's HS 2012 categories."
        )

    st.markdown(
        "Source: [WTO Tariff & Trade Data — DRC profile]("
        "https://ttd.wto.org/en/profiles/democratic-republic-of-the-congo) "
        "(partner and product trade data sourced from UN Comtrade; 2023). "
        "[Explore WTO's interactive partner and product patterns]("
        "https://ttd.wto.org/en/reports/import-export-patterns)."
    )

    st.divider()
    st.header("Selected mineral export trends")
    st.write(
        "These reported product categories are a focused view of the mineral records already in the project. "
        "They are not the DRC's complete exports."
    )
    mineral_exports = pd.read_csv(MINERAL_DATA_PATH)
    render_minerals(mineral_exports)
