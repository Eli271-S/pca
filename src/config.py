"""Central configuration: app identity, navigation labels, paths, palette and credits."""
from pathlib import Path

APP_NAME = "Polymer Characterization Assistant"
APP_SHORT_NAME = "PCA"
APP_ICON = "🧪"
APP_TAGLINE = "Educational guidance for polymer characterization"

# Navigation labels (single source of truth, reused by routing and buttons)
PAGE_HOME = "Home"
PAGE_GUIDE = "Characterization Guide"
PAGE_TECHNIQUES = "Techniques Library"
PAGE_SOFTWARE = "Software Directory"
PAGE_TUTORIALS = "Tutorials & Learning"
PAGE_ABOUT = "About"

NAV_ITEMS = [PAGE_HOME, PAGE_GUIDE, PAGE_TECHNIQUES, PAGE_SOFTWARE, PAGE_TUTORIALS, PAGE_ABOUT]
# One consistent icon set (Material Symbols) for the sidebar navigation
NAV_ICONS = {
    PAGE_HOME: "home",
    PAGE_GUIDE: "explore",
    PAGE_TECHNIQUES: "science",
    PAGE_SOFTWARE: "apps",
    PAGE_TUTORIALS: "school",
    PAGE_ABOUT: "info",
}
DEFAULT_PAGE = PAGE_HOME
NAV_STATE_KEY = "nav"

# Paths
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
IMAGE_DIR = ROOT_DIR / "assets" / "images"
BRAND_DIR = ROOT_DIR / "assets" / "brand"
LOGO_ORIGINAL = BRAND_DIR / "pca_logo.png"       # the official logo, untouched
LOGO_WEB = BRAND_DIR / "pca_logo_web.png"        # same artwork, downscaled (same proportions) for fast loading

# Credits
DEVELOPER_NAME = "Elham Sanaei"
DEVELOPER_EMAIL = "elham.sanaei271@gmail.com"
DEDICATION = "Dedicated to Dr. Gholam Ali Koohmareh, with appreciation for his academic guidance."
CREDIT_DISCLAIMER = (
    "PCA is an independent educational project. The dedication expresses appreciation only; "
    "it does not imply that the dedicatee developed, reviewed or endorsed this application."
)
CONTENT_NOTE = (
    "Scientific content is stored in JSON files (data/). Technique figures are original schematic illustrations, "
    "not experimental data. Standards and software links were checked against the publishers' pages when added; "
    "licence terms, prices and versions change, so confirm them with the vendor."
)

# Visual identity (one coherent palette for the whole application)
COLORS = {
    "navy": "#14213D",        # headings, sidebar
    "blue": "#356AE6",        # primary: buttons, links, selected items
    "teal": "#2A9D8F",        # secondary accent (borders, small highlights)
    "teal_text": "#1F7A70",   # darker teal for text on light backgrounds (contrast)
    "violet": "#8B78D1",      # sparing secondary accent
    "ice": "#F3F7FC",         # page background
    "amber": "#E9A23B",       # occasional small highlights only
    "white": "#FFFFFF",
    "border": "#D9E3F4",
    "muted": "#4A5877",
}
