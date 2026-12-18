"""Reusable UI components. All dynamic text is HTML-escaped."""
from html import escape

import base64
from functools import lru_cache

import streamlit as st

from src import decor
from src.config import (
    APP_NAME, APP_SHORT_NAME, DEDICATION, DEVELOPER_EMAIL, DEVELOPER_NAME, LOGO_WEB,
)
from src.data_loader import image_path


def hero(title: str, subtitle: str, eyebrow: str | None = None, decorated: bool = False,
         prefix: str | None = None, abbr: str | None = None) -> None:
    """Hero banner. The <h1> reads in order: prefix + title + abbr, e.g.
    'Welcome to Polymer Characterization Assistant (PCA)'."""
    pre = f'<span class="pre">{escape(prefix)}</span> ' if prefix else ""
    ab = f' <span class="abbr">{escape(abbr)}</span>' if abbr else ""
    eyebrow_html = f'<div class="pca-eyebrow">{escape(eyebrow)}</div>' if eyebrow else ""
    deco = f'<div class="deco">{decor.benzene(44)}{decor.flask(44)}</div>' if decorated else ""
    st.markdown(
        f'<div class="pca-hero">{deco}{eyebrow_html}<h1>{pre}{escape(title)}{ab}</h1><p>{escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def section_heading(title: str, caption: str | None = None) -> None:
    caption_html = f"<p>{escape(caption)}</p>" if caption else ""
    st.markdown(f'<div class="pca-section"><h2>{escape(title)}</h2>{caption_html}</div>', unsafe_allow_html=True)


def tags(items: list[str], warn: bool = False) -> str:
    cls = "pca-tag warn" if warn else "pca-tag"
    return "".join(f'<span class="{cls}">{escape(i)}</span>' for i in items)


def card(title: str, body: str, tag_items: list[str] | None = None) -> None:
    tag_html = f"<div>{tags(tag_items)}</div>" if tag_items else ""
    st.markdown(
        f'<div class="pca-card"><h4>{escape(title)}</h4>{tag_html}<p>{escape(body)}</p></div>',
        unsafe_allow_html=True,
    )


def stat(value: int | str, label: str) -> str:
    return f'<div class="pca-stat"><b>{escape(str(value))}</b><span>{escape(label)}</span></div>'


def note(text: str, warning: bool = False) -> None:
    cls = "pca-warn" if warning else "pca-note"
    st.markdown(f'<div class="{cls}">{escape(text)}</div>', unsafe_allow_html=True)


def empty_state(title: str, message: str) -> None:
    st.markdown(
        f'<div class="pca-empty"><h4>{escape(title)}</h4>{escape(message)}</div>',
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str) -> None:
    st.title(title)
    st.caption(subtitle)


def bullet_list(items: list[str]) -> None:
    for item in items:
        st.markdown(f"- {item}")


def show_image(image: dict | None) -> None:
    """Display an image entry (file, alt, caption, credit, license) with attribution."""
    if not image:
        return
    path = image_path(image.get("file"))
    if path is None:
        st.caption("Image not available.")
        return
    st.image(str(path), caption=image.get("caption"))
    kind = "Schematic illustration" if image.get("kind") == "schematic" else "Image"
    st.caption(f"{kind}. Credit: {image.get('credit', 'n/a')}. Licence/status: {image.get('license', 'n/a')}. Alt text: {image.get('alt', '')}")


def link_list(items: list[dict], title_key: str = "title") -> None:
    for it in items:
        label = it.get(title_key, it.get("url", ""))
        kind = it.get("kind") or it.get("type")
        suffix = f" ({kind})" if kind else ""
        st.markdown(f"- [{label}]({it['url']}){suffix}")


def footer() -> None:
    email = escape(DEVELOPER_EMAIL)
    st.markdown(
        f'<div class="pca-footer">'
        f"<b>{escape(APP_NAME)}</b> ({escape(APP_SHORT_NAME)}) · Educational and scientific guidance only<br>"
        f'Developed by {escape(DEVELOPER_NAME)} · <a href="mailto:{email}">{email}</a><br>'
        f"<em>{escape(DEDICATION)}</em><br>"
        "Verify critical decisions against primary literature, standards and instrument documentation.</div>",
        unsafe_allow_html=True,
    )


@lru_cache(maxsize=1)
def _logo_data_uri() -> str | None:
    """Official logo (downscaled copy, same proportions) as a data URI; cached after the first read."""
    if not LOGO_WEB.exists():
        return None
    return "data:image/png;base64," + base64.b64encode(LOGO_WEB.read_bytes()).decode("ascii")


def logo_html(page: bool = False) -> str:
    """Logo in a white card. Width follows the container and height is automatic, so it is never stretched or cropped."""
    uri = _logo_data_uri()
    if uri is None:
        return ""
    cls = "pca-logo page" if page else "pca-logo"
    return f'<div class="{cls}"><img src="{uri}" alt="PCA - Polymer Characterization Assistant logo"></div>'
