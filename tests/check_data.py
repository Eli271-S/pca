"""Data integrity checks (no Streamlit needed). Run from the project root:  python tests/check_data.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.data_loader import (  # noqa: E402
    image_path, load_properties, load_software, load_technique_categories, load_techniques, load_tutorials,
)

errors: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


techs, props, sws, tuts = load_techniques(), load_properties(), load_software(), load_tutorials()
tid = {t["id"] for t in techs}
sid = {s["id"] for s in sws}
tuid = {t["id"] for t in tuts}
check(len(tid) == len(techs), "duplicate technique ids")
check(len(sid) == len(sws), "duplicate software ids")

T_FIELDS = ["id", "name", "full_name", "category", "principle", "measures", "applications", "research_examples", "advantages",
            "limitations", "sample_prep", "software_ids", "learning_resources", "references", "distinctions", "image"]
for t in techs:
    for f in T_FIELDS:
        check(f in t and t[f] not in (None, ""), f"technique {t.get('id')}: missing {f}")
    check(t["category"] in load_technique_categories(), f"technique {t['id']}: unknown category")
    check(all(i in sid for i in t["software_ids"]), f"technique {t['id']}: unknown software id")
    check(all(d["vs"] in tid for d in t["distinctions"]), f"technique {t['id']}: unknown distinction target")
    img = t["image"]
    check(image_path(img["file"]) is not None, f"technique {t['id']}: image missing {img['file']}")
    for k in ("alt", "caption", "credit", "license", "kind"):
        check(bool(img.get(k)), f"technique {t['id']}: image missing {k}")
    for link in t["learning_resources"] + t["references"]:
        check(link["url"].startswith("https://"), f"technique {t['id']}: bad url {link['url']}")

for p in props:
    check(bool(p["techniques"]), f"property {p['id']}: no techniques")
    for e in p["techniques"]:
        check(e["id"] in tid, f"property {p['id']}: unknown technique {e['id']}")
        check(e["role"] in ("Primary", "Complementary"), f"property {p['id']}: bad role")

for s in sws:
    check(all(i in tid for i in s["techniques"]), f"software {s['id']}: unknown technique")
    check(s["website"].startswith("https://"), f"software {s['id']}: website")
    check(s.get("download_url") is None or s["download_url"].startswith("https://"), f"software {s['id']}: download url")
    check(s.get("tutorial_id") is None or s["tutorial_id"] in tuid, f"software {s['id']}: unknown tutorial")
    for d in s.get("documentation", []):
        check(d["url"].startswith("https://"), f"software {s['id']}: doc url")

for t in tuts:
    check(t["software_id"] in sid, f"tutorial {t['id']}: unknown software")
    check(len(t["steps"]) >= 5, f"tutorial {t['id']}: too few steps")
    for im in t["images"]:
        check(image_path(im["file"]) is not None, f"tutorial {t['id']}: image missing {im['file']}")
    for r in t["resources"]:
        check(r["url"].startswith("https://"), f"tutorial {t['id']}: resource url")

required_tech = {"sem", "tem", "afm", "optical", "ftir", "raman", "uvvis", "nmr", "xps", "eds", "dsc", "tga", "dma", "tma", "xrd", "bet", "dls",
                 "porosimetry", "gpc", "rheology", "tensile", "contact_angle"}
check(required_tech <= tid, f"missing techniques: {sorted(required_tech - tid)}")
check({"imagej", "originpro", "mestrenova"} <= sid, "an original software entry was removed")

if errors:
    print("FAILED:")
    print("\n".join(" - " + e for e in errors))
    sys.exit(1)
print(f"OK: {len(techs)} techniques, {len(props)} properties, {len(sws)} software entries, {len(tuts)} tutorials")
