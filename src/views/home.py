"""Home page."""
import streamlit as st

from src.components import card, footer, hero, section_heading, stat
from src.data_loader import load_properties, load_software, load_techniques, load_tutorials
from src.navigation import MODE_PROPERTY, MODE_TECHNIQUE, go_to_guide
from src.config import APP_NAME, PAGE_ABOUT, PAGE_TECHNIQUES
from src.navigation import go_to

CAPABILITIES = [
    ("Property-driven guidance", "Start from the property you want to understand and compare the techniques that can address it, including their limitations."),
    ("Techniques library", "Principle, applications, advantages, limitations, sample preparation, related software and sources for each technique."),
    ("Software directory", "External software used with characterization data, with licence status and compatibility notes. PCA does not connect to any of these programs."),
    ("Tutorials & learning", "Beginner-friendly, step-by-step workflows with links to official documentation."),
]


def render() -> None:
    hero(
        APP_NAME,
        "An educational guide that helps researchers and students understand polymer "
        "characterization techniques and choose appropriate analytical methods.",
        decorated=True,
        prefix="Welcome to",
        abbr="(PCA)",
    )

    st.markdown(
        "Welcome! Whether you are planning your first polymer analysis or comparing methods for a new "
        "material, choose a starting point below."
    )

    section_heading("Where would you like to start?")
    col1, col2 = st.columns(2)
    with col1:
        card("Explore by Property", "Pick a property of interest, such as porosity or glass transition, and compare suitable techniques.")
        st.button("Explore by Property →", key="home_prop", on_click=go_to_guide, args=(MODE_PROPERTY,))
    with col2:
        card("Explore by Technique", "Browse individual techniques to learn what they measure, when they are useful and where they fall short.")
        st.button("Explore by Technique →", key="home_tech", on_click=go_to, args=(PAGE_TECHNIQUES,))

    cols = st.columns(4)
    for col, (value, label) in zip(cols, [(len(load_techniques()), "techniques"), (len(load_properties()), "properties"),
                                          (len(load_software()), "software tools"), (len(load_tutorials()), "tutorials")]):
        col.markdown(stat(value, label), unsafe_allow_html=True)

    section_heading("What the platform offers", "Educational guidance and external software recommendations.")
    cols = st.columns(2)
    for i, (title, body) in enumerate(CAPABILITIES):
        with cols[i % 2]:
            card(title, body)

    section_heading("About this project")
    card("Project information and credits", "Developer, contact, dedication, project disclaimer and notes on the scientific content, references, illustrations and software links.")
    st.button("About PCA →", key="home_about", on_click=go_to, args=(PAGE_ABOUT,))
    footer()
