"""Global CSS: one coherent scientific identity (navy / blue / teal / violet on ice white)."""
import streamlit as st

from src.config import COLORS as C


def inject_css() -> None:
    st.markdown(
        f"""
        <style>
        /* ---------- base ---------- */
        .stApp {{ background-color: {C['ice']}; color: {C['navy']}; }}
        .block-container {{ max-width: 1100px; padding-top: 2rem; padding-bottom: 2rem; }}
        h1, h2, h3, h4 {{ color: {C['navy']}; letter-spacing: -0.015em; }}
        h1 {{ font-weight: 800; }}
        a {{ color: {C['blue']}; }}
        [data-testid="stCaptionContainer"], .stCaption {{ color: {C['muted']}; }}
        #MainMenu, footer {{ visibility: hidden; }}

        /* ---------- sidebar ---------- */
        section[data-testid="stSidebar"], [data-testid="stSidebarContent"] {{
            background: linear-gradient(180deg, {C['navy']} 0%, #1B2D55 100%);
        }}
        section[data-testid="stSidebar"] {{ border-right: 1px solid rgba(255,255,255,.08); }}
        [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] div {{ color: #DCE6FA; }}
        .pca-brand {{ font-size: 1.05rem; font-weight: 700; color: #FFFFFF !important; display:flex; align-items:center; gap:.55rem; line-height:1.25; }}
        .pca-brand-sub {{ font-size: .8rem; color: #A9BBE0 !important; margin: .35rem 0 1.1rem 0; }}

        [data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] {{ gap: .2rem; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] {{
            width: 100%; padding: .55rem .85rem; border-radius: 10px; margin: 0; position: relative;
            transition: background .15s ease; cursor: pointer;
        }}
        /* hide the radio circle; the highlighted row shows the selection */
        [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] > div:not(:has([data-testid="stMarkdownContainer"])) {{ display: none !important; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:hover {{ background: rgba(255,255,255,.08); }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {{
            background: {C['blue']}; box-shadow: 0 4px 14px rgba(53,106,230,.35);
        }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) * {{ color: #FFFFFF !important; font-weight: 600; }}
        /* the last item (About) sits below a thin divider */
        [data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:last-of-type {{ margin-top: 1.5rem; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:last-of-type::before {{
            content: ""; position: absolute; top: -0.8rem; left: .3rem; right: .3rem; height: 1px; background: rgba(255,255,255,.16);
        }}
        .pca-sidecredit {{ font-size: .75rem; color: #A9BBE0 !important; margin: 1.8rem 0 .7rem 0; padding-top: .7rem; border-top: 1px solid rgba(255,255,255,.12); }}
        .pca-logo {{ background: #FFFFFF; border-radius: 14px; padding: .65rem .8rem; box-shadow: 0 6px 18px rgba(0,0,0,.25); }}
        .pca-logo img {{ display: block; width: 100%; height: auto; max-width: 100%; }}
        .pca-logo.page {{ max-width: 340px; border: 1px solid {C['border']}; box-shadow: 0 1px 3px rgba(20,33,61,.06), 0 6px 16px rgba(20,33,61,.05); }}

        /* ---------- hero ---------- */
        .pca-hero {{
            background: linear-gradient(135deg, rgba(53,106,230,.13) 0%, rgba(139,120,209,.22) 100%), {C['white']};
            border: 1px solid rgba(53,106,230,.20); border-radius: 20px;
            padding: clamp(1.4rem, 3vw, 2.4rem) clamp(1.2rem, 3vw, 2.4rem); margin-bottom: 1.5rem; position: relative; overflow: hidden;
            box-shadow: 0 1px 3px rgba(20,33,61,.06), 0 10px 28px rgba(53,106,230,.08);
        }}
        .pca-hero .deco {{ position:absolute; right: 1.3rem; top: 1.1rem; opacity: .55; display:flex; gap:.6rem; align-items:center; }}
        .pca-hero h1 {{ margin: 0 0 .8rem 0; font-size: clamp(1.9rem, 4.2vw, 2.8rem); line-height: 1.12; font-weight: 800; color: {C['navy']}; max-width: 40rem; }}
        .pca-hero h1 .pre {{ display: block; font-size: clamp(1.05rem, 2.2vw, 1.4rem); font-weight: 500; letter-spacing: 0; color: {C['muted']}; margin-bottom: .4rem; }}
        .pca-hero h1 .abbr {{ color: {C['blue']}; white-space: nowrap; }}
        .pca-hero p {{ font-size: 1.05rem; line-height: 1.6; color: #34436A; margin: 0; max-width: 42rem; }}
        .pca-eyebrow {{ text-transform: uppercase; letter-spacing: .12em; font-size: .75rem; font-weight: 700; color: {C['blue']}; margin-bottom:.3rem; }}

        /* ---------- section headings, cards, notes ---------- */
        .pca-section {{ margin: 1.7rem 0 .8rem 0; padding-left: .8rem; border-left: 4px solid {C['blue']}; }}
        .pca-section h2 {{ font-size: 1.3rem; margin: 0; font-weight: 700; }}
        .pca-section p {{ color: {C['muted']}; margin: .2rem 0 0 0; }}

        .pca-card {{
            background: {C['white']}; border: 1px solid {C['border']}; border-radius: 14px;
            padding: 1.05rem 1.25rem; height: 100%; margin-bottom: .6rem;
            box-shadow: 0 1px 3px rgba(20,33,61,.06), 0 6px 16px rgba(20,33,61,.04);
        }}
        .pca-card h4 {{ margin: 0 0 .4rem 0; color: {C['navy']}; font-size: 1.03rem; font-weight: 700; }}
        .pca-card p {{ margin: 0; color: {C['muted']}; font-size: .93rem; line-height: 1.55; }}
        .pca-tag {{
            display: inline-block; background: rgba(53,106,230,.10); color: #2A52B8;
            border-radius: 999px; padding: .12rem .7rem; font-size: .74rem; font-weight: 600; margin: 0 .3rem .4rem 0;
        }}
        .pca-tag.warn {{ background: rgba(233,162,59,.16); color: #8A5A12; }}
        .pca-stat {{ text-align:center; background:{C['white']}; border:1px solid {C['border']}; border-radius:12px; padding:.75rem .4rem;
                     box-shadow: 0 1px 3px rgba(20,33,61,.05); }}
        .pca-stat b {{ display:block; font-size:1.5rem; color:{C['blue']}; }}
        .pca-stat span {{ font-size:.78rem; color:{C['muted']}; }}
        .pca-note {{ background:#EEF4FF; border-left:4px solid {C['teal']}; border-radius:8px; padding:.7rem 1rem; margin:.6rem 0; font-size:.92rem; color:{C['navy']}; }}
        .pca-warn {{ background:#FFF7EA; border-left:4px solid {C['amber']}; border-radius:8px; padding:.7rem 1rem; margin:.6rem 0; font-size:.92rem; color:{C['navy']}; }}
        .pca-empty {{
            background: {C['white']}; border: 1px dashed {C['blue']}; border-radius: 14px;
            padding: 1.6rem; text-align: center; color: {C['muted']};
        }}
        .pca-empty h4 {{ color: {C['navy']}; margin: 0 0 .3rem 0; }}
        .pca-about dt {{ font-weight: 700; color: {C['navy']}; margin-top: .6rem; }}
        .pca-footer {{
            margin-top: 3rem; padding-top: 1rem; border-top: 1px solid {C['border']};
            text-align: center; color: {C['muted']}; font-size: .82rem; line-height: 1.7;
        }}
        .pca-footer a {{ color: {C['blue']}; text-decoration: none; }}

        /* ---------- widgets ---------- */
        .stButton > button, .stLinkButton a {{
            border-radius: 10px; border: 1.5px solid {C['blue']}; color: {C['blue']}; background: {C['white']};
            font-weight: 600; padding: .5rem 1rem; transition: all .15s ease;
        }}
        .stButton > button:hover, .stLinkButton a:hover {{ background: {C['blue']}; color: #FFFFFF; border-color: {C['blue']}; }}
        [data-testid="stExpander"] {{ background: {C['white']}; border: 1px solid {C['border']}; border-radius: 12px; }}
        [data-testid="stVerticalBlockBorderWrapper"] {{ border-color: {C['border']}; }}
        button[role="tab"][aria-selected="true"] {{ color: {C['blue']}; }}

        /* ---------- small screens ---------- */
        @media (max-width: 640px) {{
            .block-container {{ padding-top: 1.2rem; }}
            .pca-hero .deco {{ display: none; }}
            .pca-logo.page {{ max-width: 100%; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
