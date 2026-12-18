"""Techniques Library: detailed, filterable technique pages driven by data/techniques.json."""
import streamlit as st

from src.components import bullet_list, empty_state, footer, link_list, note, page_header, show_image, tags
from src.data_loader import load_technique_categories, load_techniques, software_by_id, techniques_by_id
from src.navigation import TECH_CAT_KEY, TECH_STATE_KEY, go_to_software, go_to_technique, go_to_tutorial

ALL = "All"


def _detail(tech: dict, techs: dict[str, dict]) -> None:
    st.markdown(f'### {tech["name"]} — {tech["full_name"]}')
    st.markdown(tags([tech["category"]]), unsafe_allow_html=True)

    left, right = st.columns([3, 2])
    with left:
        show_image(tech.get("image"))
    with right:
        st.markdown("**What it measures**")
        bullet_list(tech["measures"])

    tabs = st.tabs(["Principle & uses", "Strengths & limits", "Sample preparation", "Not interchangeable", "Software & learning", "Sources"])
    with tabs[0]:
        st.markdown("**Scientific principle**")
        st.write(tech["principle"])
        st.markdown("**Applications in polymer science**")
        bullet_list(tech["applications"])
        st.markdown("**Examples of polymer-related uses**")
        bullet_list(tech["research_examples"])
    with tabs[1]:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Advantages**")
            bullet_list(tech["advantages"])
        with c2:
            st.markdown("**Limitations**")
            bullet_list(tech["limitations"])
    with tabs[2]:
        st.markdown("**Sample preparation considerations**")
        bullet_list(tech["sample_prep"])
    with tabs[3]:
        st.caption("Techniques answer different questions. These contrasts help avoid treating them as interchangeable.")
        for d in tech.get("distinctions", []):
            other = techs.get(d["vs"])
            if not other:
                continue
            st.markdown(f'**{tech["name"]} vs {other["name"]}.** {d["note"]}')
            st.button(f'Open {other["name"]} →', key=f'd_{tech["id"]}_{d["vs"]}', on_click=go_to_technique, args=(d["vs"],))
    with tabs[4]:
        sw_map = software_by_id()
        sw = [sw_map[i] for i in tech.get("software_ids", []) if i in sw_map]
        if sw:
            st.markdown("**Relevant software**")
            for s in sw:
                c1, c2 = st.columns([3, 2])
                c1.markdown(f'**{s["name"]}** · {s["status"].split("(")[0].strip()}')
                c2.button("Details →", key=f'sw_{tech["id"]}_{s["id"]}', on_click=go_to_software, args=(s["id"],))
                if s.get("tutorial_id"):
                    st.button(f'Tutorial for {s["name"]} →', key=f'tu_{tech["id"]}_{s["id"]}', on_click=go_to_tutorial, args=(s["tutorial_id"],))
        else:
            note("This technique is usually evaluated with instrument-specific software supplied by the manufacturer, which is not listed here.")
        if tech.get("learning_resources"):
            st.markdown("**Recommended learning resources**")
            link_list(tech["learning_resources"])
    with tabs[5]:
        if tech.get("references"):
            link_list(tech["references"])
        else:
            note("No standards or peer-reviewed references have been verified and added for this technique yet. "
                 "Use the learning resources and software documentation as starting points, and consult primary literature.")


def render() -> None:
    page_header("Techniques Library", "Detailed, qualified overviews of polymer characterization techniques.")
    techs_list = load_techniques()
    if not techs_list:
        empty_state("No techniques available", "Add entries to data/techniques.json.")
        footer()
        return
    techs = techniques_by_id()
    categories = load_technique_categories() or sorted({t["category"] for t in techs_list})

    if st.session_state.get(TECH_CAT_KEY) not in [ALL, *categories]:
        st.session_state[TECH_CAT_KEY] = ALL
    c1, c2 = st.columns([1, 2])
    cat = c1.selectbox("Category", [ALL, *categories], key=TECH_CAT_KEY)
    filtered = [t["id"] for t in techs_list if cat == ALL or t["category"] == cat]
    if st.session_state.get(TECH_STATE_KEY) not in filtered:
        st.session_state[TECH_STATE_KEY] = filtered[0]
    tid = c2.selectbox("Technique", filtered, format_func=lambda i: f'{techs[i]["name"]} — {techs[i]["full_name"]}', key=TECH_STATE_KEY)

    _detail(techs[tid], techs)
    footer()
