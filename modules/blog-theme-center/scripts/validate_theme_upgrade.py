#!/usr/bin/env python3
"""Validate the additive TRTT Diamond Horizon Generation 2 mobile/search candidate."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
B = "{http://www.google.com/2005/gml/b}"
BASE = ROOT / "blogger/theme/TRTT-Voyage-Diamond-Horizon.xml"
CANDIDATE = ROOT / "blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml"

def check(condition, message):
    if not condition:
        raise ValueError(message)

def validate():
    original = BASE.read_text(encoding="utf-8")
    raw = CANDIDATE.read_text(encoding="utf-8")
    root = ET.fromstring(raw)
    base_root = ET.fromstring(original)
    ids = [w.attrib.get("id") for w in root.findall(".//" + B + "widget")]
    base_ids = [w.attrib.get("id") for w in base_root.findall(".//" + B + "widget")]
    check(ids == base_ids, "Blogger widget IDs/order changed from preserved baseline")
    check("id='trtt-menu-toggle'" in raw, "Mobile menu toggle missing")
    check("aria-controls='trtt-navigation-content'" in raw and "aria-expanded='false'" in raw, "Mobile menu accessibility attributes missing")
    check("panel.classList.toggle('is-open')" in raw, "Mobile menu interaction missing")
    check("action='/search'" in raw and "method='get'" in raw and "name='q'" in raw, "Blogger GET search form missing")
    check("Search TRTT Voyage" in raw and "type='search'" in raw, "Visible accessible search input missing")
    check("href='/p/diary.html'" in raw and "href='/p/thinking-room.html'" in raw, "Journal module navigation missing")
    check("/search/label/Diary" in (ROOT / "blogger/pages/diary.html").read_text(encoding="utf-8"), "Diary archive route missing")
    check("/search/label/THINKING%20ROOM" in (ROOT / "blogger/pages/thinking-room.html").read_text(encoding="utf-8"), "Thinking Room archive route missing")
    check("https://www.trttvoyage.com/" in raw, "Official site identity missing")
    for token in ("#E98BAF", "#B77991", "#D6A542", "#11152D", "#FFFFFF"):
        check(token.lower() in raw.lower(), "Approved palette missing: " + token)
    for forbidden in ("eval(", "location.href", "window.location", "auto-publish", "GITLAB_TOKEN", "OPENROUTER_API_KEY"):
        check(forbidden.lower() not in raw.lower(), "Forbidden code/token in theme: " + forbidden)
    check("TRTT%20News24BD" in raw and "/search?q=travel" in raw, "Approved News/Travel routes changed")
    check("trttPublicIndexPost" in raw and "THINKING ROOM" in raw, "Homepage personal-content isolation missing")
    check((ROOT / "blogger/pages/diary.html").is_file() and (ROOT / "blogger/pages/thinking-room.html").is_file(), "Journal source pages missing")
    return len(ids)

if __name__ == "__main__":
    try:
        count = validate()
        print(f"PASS: Generation 2 candidate XML and contracts validated; {count} original Blogger widget IDs preserved.")
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
