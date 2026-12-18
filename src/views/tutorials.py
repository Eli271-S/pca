"""Tutorials & Learning: step-by-step workflows driven by data/tutorials.json."""
import streamlit as st

from src.components import empty_state, footer, link_list, note, page_header, section_heading, show_image, tags
from src.data_loader import load_tutorials, software_by_id, tutorials_by_id
from src.navigation import TUT_STATE_KEY, go_to_software


def render() -> None:
    page_header("Tutorials & Learning", "Beginner-friendly workflows for the main software, linked to official documentation.")
    items = load_tutorials()
    if not items:
        empty_state("No tutorials available", "Add entries to data/tutorials.json.")
        footer()
        return
    by_id = tutorials_by_id()
    ids = list(by_id)
    if st.session_state.get(TUT_STATE_KEY) not in ids:
        st.session_state[TUT_STATE_KEY] = ids[0]
    tid = st.selectbox("Tutorial", ids, format_func=lambda i: by_id[i]["title"], key=TUT_STATE_KEY)
    t = by_id[tid]
    sw = software_by_id().get(t["software_id"])

    section_heading(t["title"])
    st.markdown(tags([t["level"], "Verified menu names" if t["basis"].startswith("Menu names") else "General workflow"]), unsafe_allow_html=True)
    st.write(t["intro"])
    note(t["basis"])
    note("Important: " + t["warning"], warning=True)

    for im in t.get("images", []):
        show_image({"file": im["file"], "alt": im["alt"], "caption": im["caption"], "credit": "Original schematic generated for PCA", "license": "Original work; not a real screenshot or data", "kind": "schematic"})

    section_heading("Step by step")
    for n, s in enumerate(t["steps"], start=1):
        level = f' ({s["level"]})' if s.get("level") else ""
        with st.expander(f'Step {n}. {s["title"]}{level}', expanded=n == 1):
            st.markdown(f'**Purpose:** {s["purpose"]}')
            st.write(s["detail"])

    st.markdown("**Practical polymer example**")
    st.write(t["polymer_example"])
    section_heading("Official documentation and learning resources")
    link_list(t["resources"])
    if sw:
        st.button(f'About {sw["name"]} in the Software Directory →', key=f'tut_sw_{tid}', on_click=go_to_software, args=(sw["id"],))
    footer()
