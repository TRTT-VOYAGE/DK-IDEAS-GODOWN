#!/usr/bin/env python3
"""Validate the additive Diamond Horizon Sovereign OS Blogger theme candidate."""
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
B="{http://www.google.com/2005/gml/b}"
BASE=ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml"
CANDIDATE=ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon-Sovereign-OS.xml"
def check(condition,message):
    if not condition: raise ValueError(message)
def validate():
    base_raw=BASE.read_text(encoding="utf-8")
    raw=CANDIDATE.read_text(encoding="utf-8")
    root=ET.fromstring(raw); base_root=ET.fromstring(base_raw)
    ids=[w.attrib.get("id") for w in root.findall(".//"+B+"widget")]
    base_ids=[w.attrib.get("id") for w in base_root.findall(".//"+B+"widget")]
    check(ids==base_ids,"Original Blogger widget IDs/order changed")
    check(len(ids)==20,"Expected exactly 20 preserved Blogger widget IDs")
    for token in ("id='trtt-menu-toggle'","id='trtt-navigation-content'","id='trtt-site-search'","name='q'"):
        check(token in raw,"Mobile menu/search contract missing: "+token)
    for token in ("DR-DK SOVEREIGN AI OS","Automated GitOps &amp; AI-Driven Workflow","Headless AI-Powered Content Pipeline","ONE TEAM. ONE VISION. ONE JOURNEY."):
        check(token in raw,"Sovereign OS identity missing: "+token)
    for token in ("id='trtt-live-command'","id='trtt-live-commit'","id='trtt-live-ci'","id='trtt-live-prs'","Promise.allSettled","credentials:'omit'","maxAge = 10 * 60 * 1000"):
        check(token in raw,"Public GitHub showcase contract missing: "+token)
    for token in ("/repos/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/commits?per_page=1","/repos/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/actions/runs?per_page=1","/repos/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6/pulls?state=open&per_page=100"):
        check(token in raw,"Public GitHub metadata endpoint missing: "+token)
    for token in ("#E98BAF","#B77991","#D6A542","#11152D","#FFFFFF"):
        check(token.lower() in raw.lower(),"Approved palette missing: "+token)
    for token in ("href='/search/label/TRTT%20News24BD'","href='/search?q=travel'","href='/search/label/AI'","href='/p/travel-booking.html'","href='/p/amazon-picks.html'","href='/p/about-us.html'","href='/p/privacy-policy.html'","href='/p/disclaimer.html'","href='/p/affiliate-disclosure.html'","href='/p/contact-us.html'","href='/p/diary.html'","href='/p/thinking-room.html'"):
        check(token in raw,"Existing Blogger route missing: "+token)
    for token in ("eval(","location.href","window.location","innerHTML","GITLAB_TOKEN","OPENROUTER_API_KEY","BLOGGER_CLIENT_SECRET","TELEGRAM_BOT_TOKEN"):
        check(token.lower() not in raw.lower(),"Unsafe code or secret reference found: "+token)
    check("https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS" in raw,"Sovereign OS repository link missing")
    check("https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6" in raw,"Command Center repository link missing")
    return len(ids)
if __name__=="__main__":
    count=validate()
    print(f"PASS: Sovereign OS theme XML and public-window contracts validated; {count} original Blogger widget IDs preserved.")
