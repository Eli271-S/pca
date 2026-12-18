"""Loading of the JSON scientific database. No scientific content lives in code."""
import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from src.config import DATA_DIR, IMAGE_DIR


@lru_cache(maxsize=None)
def _read_json(filename: str) -> dict[str, Any]:
    path = DATA_DIR / filename
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_techniques() -> list[dict]:
    return _read_json("techniques.json").get("techniques", [])


def load_technique_categories() -> list[str]:
    return _read_json("techniques.json").get("categories", [])


def load_properties() -> list[dict]:
    return _read_json("properties.json").get("properties", [])


def load_software() -> list[dict]:
    return _read_json("software.json").get("software", [])


def load_tutorials() -> list[dict]:
    return _read_json("tutorials.json").get("tutorials", [])


def techniques_by_id() -> dict[str, dict]:
    return {t["id"]: t for t in load_techniques()}


def software_by_id() -> dict[str, dict]:
    return {s["id"]: s for s in load_software()}


def tutorials_by_id() -> dict[str, dict]:
    return {t["id"]: t for t in load_tutorials()}


def image_path(relative: str | None) -> Path | None:
    """Resolve an image path stored in JSON (relative to assets/images). None if missing."""
    if not relative:
        return None
    path = IMAGE_DIR / relative
    return path if path.exists() else None
