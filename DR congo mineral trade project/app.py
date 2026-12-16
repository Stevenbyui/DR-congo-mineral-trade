import base64
from pathlib import Path

import streamlit as st

from app_pages.learning import (
    render_careers_and_quiz,
    render_everyday_technology,
    render_mineral_lab,
    render_start_here,
)
from app_pages.news import render_mineral_news
from app_pages.routes import render_routes
from app_pages.trade import render_trade


APP_DIR = Path(__file__).resolve().parent
LOGO_PATH = APP_DIR / "drc logo.jpg"
BACKGROUND_PATH = APP_DIR / "assets" / "drc-learning-landscape.svg"
st.set_page_config(
    page_title="DRC mineral discovery",
    layout="wide",
    initial_sidebar_state="expanded",
)


background_svg = base64.b64encode(BACKGROUND_PATH.read_bytes()).decode("ascii")
st.html(
    f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image:
            linear-gradient(135deg, rgba(4, 13, 20, 0.58), rgba(4, 13, 20, 0.70)),
            url("data:image/svg+xml;base64,{background_svg}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
        [data-testid="stMain"], [data-testid="stHeader"] {{
            background: transparent;
        }}
        [data-testid="stSidebar"] {{
            background: rgba(5, 14, 21, 0.88);
            backdrop-filter: blur(8px);
        }}
        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stMetric"],
        [data-testid="stExpander"] {{
            background-color: #4a3025;
            border: 1px solid #b88458;
            border-radius: 14px;
        }}
        [data-testid="stVerticalBlockBorderWrapper"] :is(h1, h2, h3, h4, p, label, span, li),
        [data-testid="stMetric"] *,
        [data-testid="stExpander"] * {{
            color: #fffaf6;
        }}
        [data-testid="stForm"],
        [data-testid="stAlert"] {{
            background-color: #4a3025;
            border: 1px solid #b88458;
            border-radius: 14px;
            color: #fffaf6;
        }}
        [data-testid="stSelectbox"] [data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div,
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input,
        [data-testid="stTimeInput"] input {{
            background-color: #4a3025 !important;
            border-color: #b88458 !important;
            color: #fffaf6 !important;
        }}
        [data-testid="stSelectbox"] [data-baseweb="select"] *,
        [data-testid="stMultiSelect"] [data-baseweb="select"] *,
        [data-baseweb="popover"] [role="option"] {{
            color: #fffaf6 !important;
        }}
        [data-baseweb="popover"] ul {{
            background-color: #4a3025 !important;
            border: 1px solid #b88458;
        }}
        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {{
            background-color: #4a3025;
            border: 1px solid #b88458;
            border-radius: 10px;
            color: #fffaf6;
            padding: 6px 10px;
        }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label {{
            background: transparent !important;
            border: 0 !important;
            border-radius: 0;
            padding: 0;
        }}
        [data-testid="stButton"] button,
        [data-testid="stFormSubmitButton"] button {{
            background-color: #4a3025;
            border: 1px solid #b88458;
            color: #fffaf6;
        }}
    </style>
    """
)


if LOGO_PATH.exists():
    st.logo(str(LOGO_PATH), size="large")

page = st.navigation(
    {
        "Learn": [
            st.Page(
                render_start_here,
                title="Start here",
                icon=":material/home:",
                default=True,
            ),
            st.Page(
                render_mineral_lab,
                title="Mineral lab",
                icon=":material/science:",
            ),
            st.Page(
                render_everyday_technology,
                title="Everyday technology",
                icon=":material/devices:",
            ),
        ],
        "Careers & study": [
            st.Page(
                render_careers_and_quiz,
                title="Explore careers and study",
                icon=":material/school:",
            ),
        ],
        "Trade": [
            st.Page(
                render_mineral_news,
                title="Mineral news",
                icon=":material/newspaper:",
            ),
            st.Page(
                render_trade,
                title="Trade & exports",
                icon=":material/public:",
                url_path="trade-exports",
            ),
            st.Page(
                render_routes,
                title="Trade routes",
                icon=":material/route:",
            ),
        ],
    },
    position="sidebar",
    expanded=True,
)

with st.sidebar:
    st.divider()
    st.caption("For curious learners and future problem-solvers")

page.run()
