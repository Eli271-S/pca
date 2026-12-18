"""Sidebar navigation and session-state routing (so buttons can change pages)."""
import streamlit as st

from src.config import (
    APP_NAME, APP_TAGLINE, DEFAULT_PAGE, DEVELOPER_NAME, NAV_ICONS, NAV_ITEMS, NAV_STATE_KEY,
    PAGE_GUIDE, PAGE_SOFTWARE, PAGE_TECHNIQUES, PAGE_TUTORIALS,
)
from src import decor
from src.components import logo_html

TECH_STATE_KEY = "tech_sel"
TECH_CAT_KEY = "tech_cat"
TUT_STATE_KEY = "tut_sel"
SW_STATE_KEY = "sw_focus"
GUIDE_MODE_KEY = "guide_mode"
MODE_PROPERTY = "Explore by Property"
MODE_TECHNIQUE = "Explore by Technique"


def go_to(page: str) -> None:
    """Callback for buttons: switch the active page."""
    st.session_state[NAV_STATE_KEY] = page


def go_to_technique(technique_id: str) -> None:
    """Callback: open the Techniques Library on a given technique."""
    st.session_state[NAV_STATE_KEY] = PAGE_TECHNIQUES
    st.session_state[TECH_CAT_KEY] = "All"
    st.session_state[TECH_STATE_KEY] = technique_id


def go_to_tutorial(tutorial_id: str) -> None:
    st.session_state[NAV_STATE_KEY] = PAGE_TUTORIALS
    st.session_state[TUT_STATE_KEY] = tutorial_id


def go_to_guide(mode: str) -> None:
    st.session_state[NAV_STATE_KEY] = PAGE_GUIDE
    st.session_state[GUIDE_MODE_KEY] = mode


def go_to_software(software_id: str) -> None:
    st.session_state[NAV_STATE_KEY] = PAGE_SOFTWARE
    st.session_state[SW_STATE_KEY] = software_id


def _nav_label(page: str) -> str:
    """Radio label with a consistent Material icon; the stored value stays the plain page name."""
    icon = NAV_ICONS.get(page)
    return f":material/{icon}: {page}" if icon else page


def render_sidebar() -> str:
    if NAV_STATE_KEY not in st.session_state:
        st.session_state[NAV_STATE_KEY] = DEFAULT_PAGE
    with st.sidebar:
        st.markdown(f'<div class="pca-brand">{decor.flask(26, "#9DB7F5", "#8B78D1")} <span>{APP_NAME}</span></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="pca-brand-sub">{APP_TAGLINE}</div>', unsafe_allow_html=True)
        st.radio("Navigation", NAV_ITEMS, key=NAV_STATE_KEY, label_visibility="collapsed", format_func=_nav_label)
        st.markdown(f'<div class="pca-sidecredit">Developed by {DEVELOPER_NAME}</div>', unsafe_allow_html=True)
        logo = logo_html()
        if logo:
            st.markdown(logo, unsafe_allow_html=True)
    return st.session_state[NAV_STATE_KEY]
