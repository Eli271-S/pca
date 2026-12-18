"""Smoke test of every page using a STUB of Streamlit (checks Python logic, not real rendering).
Run from the project root:  python tests/smoke_test_stub.py   (real Streamlit is not needed)"""
import sys, types
from unittest.mock import MagicMock
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class State(dict):
    def __getattr__(self, k): return self[k]
    def __setattr__(self, k, v): self[k] = v

state = State(); calls = {"html": [], "images": [], "links": [], "buttons": []}
class Ctx:
    """Stub for column/tab/expander/container objects: context manager that delegates widget calls to st.*"""
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def __getattr__(self, name):
        return getattr(st, name)

def _n(spec): return spec if isinstance(spec, int) else len(spec)
st = types.ModuleType("streamlit")
st.session_state = state
st.set_page_config = lambda **k: None
def md(body, **k): calls["html"].append(str(body))
for name in ("markdown", "write", "caption", "title", "subheader", "text"): setattr(st, name, md)
def columns(spec, **k): return [Ctx() for _ in range(_n(spec))]
st.columns = columns
st.tabs = lambda labels: [Ctx() for _ in labels]
st.expander = lambda *a, **k: Ctx()
st.container = lambda *a, **k: Ctx()
st.sidebar = Ctx()
def widget(label, options, key=None, format_func=None, index=0, **k):
    if key and key in state and state[key] in options: val = state[key]
    else: val = options[index]
    if key: state[key] = val
    if format_func:
        [format_func(o) for o in options]
    return val
st.selectbox = widget; st.radio = widget
st.multiselect = lambda *a, **k: []
st.text_input = lambda *a, **k: ""
def button(label, key=None, on_click=None, args=(), **k):
    calls["buttons"].append((key, on_click, args)); return False
st.button = button
st.link_button = lambda label, url, **k: calls["links"].append(url)
def image(p, **k):
    import os; assert os.path.exists(p), p; calls["images"].append(p)
st.image = image
sys.modules["streamlit"] = st

from src.views import PAGES
from src.config import NAV_ITEMS, PAGE_GUIDE, PAGE_TECHNIQUES, PAGE_SOFTWARE, PAGE_TUTORIALS, PAGE_HOME
from src import navigation as nav, data_loader as dl
from src.styles import inject_css

assert "References" not in NAV_ITEMS, NAV_ITEMS
assert len(PAGES) == 6 and "About" in NAV_ITEMS, NAV_ITEMS

inject_css(); nav.render_sidebar()
for p in NAV_ITEMS: PAGES[p](); print("page ok:", p)

# every technique page
for t in dl.load_techniques():
    state[nav.TECH_CAT_KEY] = "All"; state[nav.TECH_STATE_KEY] = t["id"]; PAGES[PAGE_TECHNIQUES]()
print("technique pages:", len(dl.load_techniques()))
# every category filter
for c in dl.load_technique_categories():
    state[nav.TECH_CAT_KEY] = c; state.pop(nav.TECH_STATE_KEY, None); PAGES[PAGE_TECHNIQUES]()
# guide: every property and every technique
for p in dl.load_properties():
    state[nav.GUIDE_MODE_KEY] = nav.MODE_PROPERTY; state["guide_prop"] = p["name"]; PAGES[PAGE_GUIDE]()
for t in dl.load_techniques():
    state[nav.GUIDE_MODE_KEY] = nav.MODE_TECHNIQUE; state["guide_tech"] = t["id"]; PAGES[PAGE_GUIDE]()
# software: focus each + unfiltered
for s in dl.load_software():
    state[nav.SW_STATE_KEY] = s["id"]; PAGES[PAGE_SOFTWARE]()
state[nav.SW_STATE_KEY] = None; PAGES[PAGE_SOFTWARE]()
# tutorials
for t in dl.load_tutorials():
    state[nav.TUT_STATE_KEY] = t["id"]; PAGES[PAGE_TUTORIALS]()

# navigation callbacks
nav.go_to_technique("bet"); assert state["nav"] == PAGE_TECHNIQUES and state[nav.TECH_STATE_KEY] == "bet"
nav.go_to_tutorial("mnova"); assert state["nav"] == PAGE_TUTORIALS
nav.go_to_software("trios"); assert state["nav"] == PAGE_SOFTWARE
nav.go_to_guide(nav.MODE_PROPERTY); assert state["nav"] == PAGE_GUIDE
# every 'Open technique' button targets an existing technique
ids = {t["id"] for t in dl.load_techniques()}
for key, fn, args in calls["buttons"]:
    if fn is nav.go_to_technique: assert args[0] in ids, (key, args)

html = "\n".join(calls["html"])
for needle in ("Elham Sanaei", "elham.sanaei271@gmail.com", "Dr. Gholam Ali Koohmareh", "with appreciation for his academic guidance"):
    assert needle in html, needle
print("credits present; images rendered:", len(calls["images"]), "; link buttons:", len(calls["links"]))

# ---- visual-identity update checks ----
import hashlib, re
from src.config import LOGO_ORIGINAL, LOGO_WEB, PAGE_ABOUT
from PIL import Image
txt = re.sub(r"<[^>]+>", "", html)
text_flat = re.sub(r"\s+", " ", txt)
assert "Welcome to Polymer Characterization Assistant (PCA)" in text_flat, "hero heading text"
assert "polyline" not in html, "the zigzag polymer-chain graphic must be gone"
assert 'class="pca-logo"' in html and "data:image/png;base64," in html, "sidebar logo missing"
assert 'alt="PCA - Polymer Characterization Assistant logo"' in html
o, w = Image.open(LOGO_ORIGINAL), Image.open(LOGO_WEB)
assert abs(o.size[0] / o.size[1] - w.size[0] / w.size[1]) < 0.002, "logo proportions changed"
PAGES[PAGE_ABOUT]()
about_html = "\n".join(calls["html"])
for needle in ("Polymer Characterization Assistant (PCA)", "Elham Sanaei", "elham.sanaei271@gmail.com", "Dr. Gholam Ali Koohmareh",
               "does not imply that the dedicatee developed, reviewed or endorsed", "schematic illustrations"):
    assert needle in about_html or needle in "\n".join(str(c) for c in calls["html"]), needle
print("original logo sha256:", hashlib.sha256(LOGO_ORIGINAL.read_bytes()).hexdigest()[:16], "| web copy:", w.size, "| original:", o.size)
print("ALL SMOKE TESTS PASSED")
