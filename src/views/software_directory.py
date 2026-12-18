"""Software Directory: external software recommendations (no integration)."""
import streamlit as st

from src.components import empty_state, footer, link_list, note, page_header, tags
from src.data_loader import load_software, techniques_by_id
from src.navigation import SW_STATE_KEY, go_to_tutorial

ALL = "All"


def _kind(status: str) -> str:
    if status.startswith("Free, open"):
        return "Free, open source"
    if status.startswith("Free for"):
        return "Free for academic / non-commercial use"
    if status.startswith("Commercial"):
        return "Commercial"
    return "Instrument-dependent"


def _card(s: dict, techs: dict[str, dict]) -> None:
    names = [techs[t]["name"] for t in s["techniques"] if t in techs]
    with st.container(border=True):
        st.markdown(f'#### {s["name"]}')
        st.markdown(tags([s["category"], _kind(s["status"])]), unsafe_allow_html=True)
        st.write(s["purpose"])
        st.markdown(f'**Relevant techniques:** {", ".join(names) if names else "n/a"}')
        st.markdown(f'**Typical polymer applications:** {s["polymer_applications"]}')
        st.markdown(f'**Status:** {s["status"]}')
        st.caption(s["status_detail"])
        note("Compatibility: " + s["compatibility"], warning=True)
        c1, c2, c3 = st.columns(3)
        c1.link_button("Official website", s["website"])
        if s.get("download_url"):
            c2.link_button("Official download page", s["download_url"])
        else:
            c2.caption("No public download page verified; obtain via the vendor or instrument.")
        if s.get("tutorial_id"):
            c3.button("Tutorial →", key=f'swtut_{s["id"]}', on_click=go_to_tutorial, args=(s["tutorial_id"],))
        if s.get("documentation"):
            st.markdown("**Documentation and learning resources**")
            link_list(s["documentation"])


def render() -> None:
    page_header("Software Directory", "External software commonly used with characterization data. PCA does not integrate with or control these programs.")
    software = load_software()
    if not software:
        empty_state("No software listed", "Add entries to data/software.json.")
        footer()
        return
    techs = techniques_by_id()

    focus = st.session_state.get(SW_STATE_KEY)
    if focus:
        st.button("← Show all software", key="sw_clear", on_click=lambda: st.session_state.update({SW_STATE_KEY: None}))
        for s in software:
            if s["id"] == focus:
                _card(s, techs)
        footer()
        return

    note("Many programs are manufacturer-specific: they work with that manufacturer's instruments and file formats. Always read the compatibility note and confirm licensing with the vendor.")
    categories = sorted({s["category"] for s in software})
    kinds = sorted({_kind(s["status"]) for s in software})
    tech_ids = sorted({t for s in software for t in s["techniques"] if t in techs}, key=lambda i: techs[i]["name"])
    c1, c2, c3 = st.columns(3)
    cat = c1.selectbox("Category", [ALL, *categories])
    kind = c2.selectbox("Licence status", [ALL, *kinds])
    tech = c3.selectbox("Technique", [ALL, *tech_ids], format_func=lambda i: i if i == ALL else techs[i]["name"])

    shown = [s for s in software
             if (cat == ALL or s["category"] == cat) and (kind == ALL or _kind(s["status"]) == kind) and (tech == ALL or tech in s["techniques"])]
    st.caption(f"{len(shown)} program(s) shown")
    if not shown:
        empty_state("No matches", "Try different filters.")
    for s in shown:
        _card(s, techs)
    footer()
