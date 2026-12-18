"""Page registry: maps navigation labels to render functions."""
from src.config import PAGE_ABOUT, PAGE_GUIDE, PAGE_HOME, PAGE_SOFTWARE, PAGE_TECHNIQUES, PAGE_TUTORIALS
from src.views import about, characterization_guide, home, software_directory, techniques_library, tutorials

PAGES = {
    PAGE_HOME: home.render,
    PAGE_GUIDE: characterization_guide.render,
    PAGE_TECHNIQUES: techniques_library.render,
    PAGE_SOFTWARE: software_directory.render,
    PAGE_TUTORIALS: tutorials.render,
    PAGE_ABOUT: about.render,
}
