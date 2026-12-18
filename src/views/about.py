"""About: project information, credits and notes on the scientific content."""
from html import escape

import streamlit as st

from src.components import footer, logo_html, page_header, section_heading
from src.config import (
    APP_NAME, APP_SHORT_NAME, CONTENT_NOTE, CREDIT_DISCLAIMER, DEDICATION, DEVELOPER_EMAIL, DEVELOPER_NAME,
)


def render() -> None:
    page_header("About", "Project information, credits and notes on the scientific content.")
    logo = logo_html(page=True)
    if logo:
        st.markdown(logo, unsafe_allow_html=True)

    section_heading("Project")
    st.markdown(f"**{APP_NAME} ({APP_SHORT_NAME})** is an educational and scientific guidance platform that helps researchers and students "
                "understand polymer characterization techniques and select appropriate analytical methods.")
    st.caption("PCA does not integrate with external laboratory software, does not operate instruments, and does not analyse spectra or images.")

    section_heading("Developer and contact")
    st.markdown(f"**Developed by:** {DEVELOPER_NAME}  \n**Contact:** [{DEVELOPER_EMAIL}](mailto:{DEVELOPER_EMAIL})")

    section_heading("Dedication")
    st.markdown(f"*{escape(DEDICATION)}*")
    st.caption(CREDIT_DISCLAIMER)

    section_heading("Scientific content, references, illustrations and software links")
    st.caption(CONTENT_NOTE)
    st.markdown(
        "- **Scientific content** is kept in JSON files, separate from the application code.\n"
        "- **References and sources** are attached to the content they support: the Sources tab of each technique, "
        "the documentation links of each program and the resource lists of each tutorial.\n"
        "- **Illustrations** are original schematic figures, labelled as such. They are not experimental data.\n"
        "- **Software links** point to the vendors' official pages; check licensing and compatibility with the vendor."
    )
    footer()
