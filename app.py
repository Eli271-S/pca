"""Polymer Characterization Assistant (PCA) - application entry point.

Run with:  streamlit run app.py
"""
import streamlit as st

from src.config import APP_ICON, APP_NAME
from src.navigation import render_sidebar
from src.styles import inject_css
from src.views import PAGES

st.set_page_config(page_title=APP_NAME, page_icon=APP_ICON, layout="wide")


def main() -> None:
    inject_css()
    current_page = render_sidebar()
    PAGES[current_page]()


main()
