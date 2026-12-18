"""Characterization Guide: explore by property or by technique."""
import streamlit as st

from src.components import bullet_list, empty_state, footer, note, page_header, section_heading, tags
from src.data_loader import load_properties, techniques_by_id
from src.navigation import GUIDE_MODE_KEY, MODE_PROPERTY, MODE_TECHNIQUE, go_to_technique


def _property_mode(props: list[dict], techs: dict[str, dict]) -> None:
    by_name = {p["name"]: p for p in props}
    choice = st.selectbox("Property of interest", list(by_name), key="guide_prop")
    prop = by_name[choice]
    section_heading(prop["name"])
    st.write(prop["meaning"])

    st.markdown("**Suitable techniques**")
    ordered = sorted(prop["techniques"], key=lambda t: 0 if t["role"] == "Primary" else 1)
    for entry in ordered:
        tech = techs.get(entry["id"])
        if not tech:
            continue
        with st.expander(f'{tech["name"]} — {tech["full_name"]}  ·  {entry["role"]}', expanded=entry["role"] == "Primary" and entry is ordered[0]):
            st.markdown(tags([entry["role"], tech["category"]]), unsafe_allow_html=True)
            st.markdown(f'**Why it is relevant:** {entry["why"]}')
            st.markdown(f'**What it provides:** {entry["provides"]}')
            st.markdown(f'**Limitations:** {entry["limitations"]}')
            st.button(f'Open {tech["name"]} page →', key=f'g_{prop["id"]}_{entry["id"]}', on_click=go_to_technique, args=(entry["id"],))
    note(prop["comparison"])


def _technique_mode(props: list[dict], techs: dict[str, dict]) -> None:
    ids = list(techs)
    tid = st.selectbox("Technique", ids, format_func=lambda i: f'{techs[i]["name"]} — {techs[i]["full_name"]}', key="guide_tech")
    tech = techs[tid]
    section_heading(f'{tech["name"]}: which properties does it inform?', tech["principle"])
    found = False
    for p in props:
        for entry in p["techniques"]:
            if entry["id"] == tid:
                found = True
                with st.expander(f'{p["name"]}  ·  {entry["role"]}'):
                    st.markdown(f'**Why it is relevant:** {entry["why"]}')
                    st.markdown(f'**What it provides:** {entry["provides"]}')
                    st.markdown(f'**Limitations:** {entry["limitations"]}')
                    st.caption(p["comparison"])
    if not found:
        empty_state("No properties linked yet", "This technique is not yet linked to a property in data/properties.json.")
    st.button(f'Open the full {tech["name"]} page →', key="g_open_tech", on_click=go_to_technique, args=(tid,))


def render() -> None:
    page_header("Characterization Guide", "Find suitable techniques for a property, or see which properties a technique can address.")
    props, techs = load_properties(), techniques_by_id()
    if not props or not techs:
        empty_state("No content available", "Add entries to data/properties.json and data/techniques.json.")
        footer()
        return

    if GUIDE_MODE_KEY not in st.session_state:
        st.session_state[GUIDE_MODE_KEY] = MODE_PROPERTY
    st.radio("Mode", [MODE_PROPERTY, MODE_TECHNIQUE], key=GUIDE_MODE_KEY, horizontal=True, label_visibility="collapsed")

    if st.session_state[GUIDE_MODE_KEY] == MODE_PROPERTY:
        _property_mode(props, techs)
    else:
        _technique_mode(props, techs)
    footer()
