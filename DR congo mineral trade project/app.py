import base64
from pathlib import Path

import pandas as pd
import streamlit as st
from supabase import create_client

from app_pages.learning import (
    render_careers_and_quiz,
    render_everyday_technology,
    render_mineral_lab,
    render_start_here,
)
from app_pages.minerals import render_minerals
from app_pages.routes import render_routes
from app_pages.trade import render_trade


APP_DIR = Path(__file__).resolve().parent
LOGO_PATH = APP_DIR / "drc logo.jpg"
BACKGROUND_PATH = APP_DIR / "assets" / "drc-learning-landscape.svg"
EXPORT_COLUMNS = ["mineral", "year", "export_value_usd_billions", "source"]

st.set_page_config(
    page_title="DRC mineral discovery",
    page_icon="🇨🇩",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(ttl=900, show_spinner=False)
def load_mineral_exports(supabase_url: str, supabase_key: str) -> pd.DataFrame:
    client = create_client(supabase_url, supabase_key)
    response = (
        client.table("mineral_exports")
        .select("mineral,year,export_value_usd_billions,source")
        .order("year")
        .execute()
    )
    return pd.DataFrame(response.data, columns=EXPORT_COLUMNS)


def get_supabase_credentials() -> tuple[str, str] | None:
    try:
        supabase_url = st.secrets.get("SUPABASE_URL")
        supabase_key = st.secrets.get("SUPABASE_PUBLISHABLE_KEY")
    except Exception:
        return None

    if not supabase_url or not supabase_key:
        return None
    return str(supabase_url), str(supabase_key)


def show_export_page(page: str) -> None:
    credentials = get_supabase_credentials()
    if credentials is None:
        st.info(
            "This data page needs the Supabase connection. Add the two Supabase "
            "values to the secrets file in the .streamlit folder; the learning pages work without it."
        )
        return

    try:
        exports = load_mineral_exports(*credentials)
    except Exception:
        st.warning(
            "I couldn't load the export records. Check the Supabase connection "
            "and the mineral_exports table, then refresh this page."
        )
        return

    if exports.empty:
        st.info(
            "The export table is connected but has no records yet. Add sourced "
            "records to Supabase to make these charts appear."
        )
        return

    if page == "Mineral exports":
        render_minerals(exports)
    else:
        render_trade(exports)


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


with st.sidebar:
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=145)
    st.markdown("## 🇨🇩 DRC mineral discovery")
    st.caption("⛏️ Learn · explore · imagine")
    page_icons = {
        "Start here": "🚀",
        "Mineral lab": "🧪",
        "Everyday technology": "📱",
        "Careers & quiz": "🎯",
        "Mineral exports": "📊",
        "Trade & exports": "🌍",
        "Trade routes": "🗺️",
    }
    page = st.radio(
        "Choose a section",
        list(page_icons),
        format_func=lambda section: f"{page_icons[section]}  {section}",
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("For curious learners and future problem-solvers")


if page == "Start here":
    render_start_here()
elif page == "Mineral lab":
    render_mineral_lab()
elif page == "Everyday technology":
    render_everyday_technology()
elif page == "Careers & quiz":
    render_careers_and_quiz()
elif page in {"Mineral exports", "Trade & exports"}:
    show_export_page(page)
else:
    render_routes()
