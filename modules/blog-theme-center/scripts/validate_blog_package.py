#!/usr/bin/env python3
"""Offline validation for the TRTT Voyage Blogger-ready source package."""
import json,sys,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; B="{http://www.google.com/2005/gml/b}"
REQ={"Header1","LinkList74","Blog1","PopularPosts1","PopularPosts2","Label1","PageList1","ContactForm1","Profile1","ReportAbuse1"}
OLD={"LinkList70","LinkList71","LinkList75","HTML1","PopularPosts3","HTML6","Label3","Image150","LinkList78","LinkList76"}
COLORS={"#E98BAF","#B77991","#D6A542","#11152D","#FFFFFF","#67E8F9","#FFD700"}
def fail(s): print("FAIL:",s,file=sys.stderr); raise SystemExit(1)
def load(p):
 try:return json.loads((ROOT/p).read_text(encoding="utf-8"))
 except Exception as e:fail(f"Invalid JSON {p}: {e}")
def main():
 p=ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml"
 if not p.is_file():fail("Theme XML missing")
 raw=p.read_text(encoding="utf-8")
 try:root=ET.fromstring(raw)
 except ET.ParseError as e:fail(f"XML malformed: {e}")
 for token in ("eval(","location.href","window.location","location.replace","location.assign","deleted='true'",'deleted="true"',"auto-publish","Mitti","Way2Themes","FlightScoutPro","trttnews24bd.blogspot.com","trtt-thinking-room-trigger"):
  if token.lower() in raw.lower():fail("Forbidden theme token: "+token)
 if "https://www.trttvoyage.com/" not in (ROOT/"README.md").read_text(encoding="utf-8"):fail("Official site URL missing from README")
 for c in COLORS:
  if c.lower() not in raw.lower():fail("Palette token missing: "+c)
 widgets=root.findall(".//"+B+"widget"); ids=[w.attrib.get("id","") for w in widgets]
 if len(ids)!=len(set(ids)):fail("Duplicate widget IDs")
 if REQ-set(ids):fail("Required widgets missing: "+", ".join(sorted(REQ-set(ids))))
 if OLD-set(ids):fail("Preserved widgets missing: "+", ".join(sorted(OLD-set(ids))))
 menu=root.find(".//"+B+"widget[@id='LinkList74']/"+B+"widget-settings")
 if menu is None:fail("Main menu missing")
 m={x.attrib.get("name"):(x.text or "").strip() for x in menu.findall(B+"widget-setting")}
 expected={"text-0":"Home","link-0":"/","text-1":"News","link-1":"/search/label/TRTT%20News24BD","text-2":"Travel","link-2":"/search?q=travel","text-3":"AI","link-3":"/search/label/AI","text-4":"Tools","link-4":"https://cocvghuj-trtt-news-bot.vercel.app/super-app","text-5":"About","link-5":"/p/about-us.html"}
 for k,v in expected.items():
  if m.get(k)!=v:fail("Menu mismatch "+k)
 blog=root.find(".//"+B+"widget[@id='Blog1']/"+B+"widget-settings")
 if blog is None:fail("Blog1 settings missing")
 bs={x.attrib.get("name"):(x.text or "").strip() for x in blog.findall(B+"widget-setting")}
 for k in ("showAuthor","showTimestamp","showLabels","showCommentLink"):
  if bs.get(k)!="true":fail("Blog1 "+k+" must be true")
 if bs.get("showShareButtons")!="false":fail("Blog share buttons must be false")
 blog_widget=root.find(".//"+B+"widget[@id='Blog1']")
 includes={x.attrib.get("id","") for x in blog_widget.findall(B+"includable")}
 required_includes={"main","post","postsLoop","comments","pagination","feedLinks","status-message","nextprev","postMetadataJSON","commentForm"}
 if required_includes-includes:fail("Blog1 includables missing: "+", ".join(sorted(required_includes-includes)))
 for bad in ("adsbygoogle","facebook.com","twitter.com/share","pinterest.com/pin","linkedin.com/share","disqus.com","nth.png","lh3.googleusercontent.com"):
  if bad in raw.lower():fail("Unapproved ad/social/placeholder asset remains in theme: "+bad)
 for u in ("https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M","https://t.me/trttnews24bd","https://buymeacoffee.com/engrtaher20"):
  if u not in raw:fail("Approved public footer link missing")
 for bad in ("facebook.com","linkedin.com/in/","+39","engrtaher2017@gmail.com"):
  if bad in raw.lower():fail("Unapproved personal/social URL or contact pattern: "+bad)
 if "Pinterest" in raw and "pinterest.com/" not in raw:fail("Pinterest URL is not verified")
 travel=load(Path("data/travelpayout-partners.json")); partners=travel.get("partners",[])
 if len(partners)!=40 or travel.get("sourceInventory",{}).get("excludedEntries")!=3:fail("Expected 40 active Travelpayout entries and 3 exclusions")
 if any("gigsky" in (x.get("name","")+x.get("shortUrl","")).lower() for x in partners):fail("GigSky must be excluded")
 if any(not x.get("shortUrl","").startswith("https://") or x.get("marker")!="787950" for x in partners):fail("Invalid Travelpayout link or marker")
 amazon=load(Path("data/amazon-picks.json")); products=amazon.get("products",[])
 if len(products)!=6 or any(not x.get("url","").startswith("https://amzn.to/") for x in products):fail("Amazon catalog must contain exactly six valid short links")
 titles={"travel-booking.html":"Travel Booking & Services","amazon-picks.html":"Amazon Picks","about-us.html":"From Vision to Global Brand!","privacy-policy.html":"Privacy Notice","disclaimer.html":"Disclaimer","affiliate-disclosure.html":"Affiliate Disclosure","contact-us.html":"Connect with TRTT Voyage"}
 for name,title in titles.items():
  f=ROOT/"blogger/pages"/name
  if not f.is_file():fail("Missing page "+name)
  html=f.read_text(encoding="utf-8")
  if "787950" not in html or title not in html:fail("Page title/marker missing "+name)
  if "<script" in html.lower() or "onclick=" in html.lower():fail("Script/event handler in page "+name)
 t=(ROOT/"blogger/pages/travel-booking.html").read_text(); a=(ROOT/"blogger/pages/amazon-picks.html").read_text()
 if any(x["shortUrl"] not in t for x in partners):fail("Travel page missing an active partner link")
 if any(x["url"] not in a for x in products):fail("Amazon page missing an approved link")

 # Command Center theme contract.
 if "data:view.isHomepage" not in raw or "data:post.labels any" not in raw or "trttPublicIndexPost" not in raw:fail("Homepage personal-label isolation is missing")
 for label in ("Diary","My dairy","My Dairy","THINKING ROOM","Thinking Room"):
  if label not in raw:fail("Homepage exclusion label missing: "+label)
 if "data:label.name != &quot;TRTT News24BD&quot;" not in raw:fail("Legacy TRTT News label chips are not suppressed")
 if "id='trtt-theme-toggle'" not in raw or "aria-pressed='false'" not in raw or "trtt-voyage-theme-mode" not in raw:fail("Accessible Dark/Light theme control missing")
 if "localStorage.setItem(storageKey, nextMode)" not in raw or "matchMedia('(prefers-color-scheme: dark)')" not in raw:fail("Theme preference persistence/system default missing")
 if raw.count("class='trtt-discover-card'")!=4:fail("Homepage must contain exactly four discovery cards")
 for route in ("/p/travel-booking.html","/p/amazon-picks.html","/p/privacy-policy.html","/p/disclaimer.html","/p/affiliate-disclosure.html","/p/contact-us.html"):
  if route not in raw:fail("Homepage/footer destination missing: "+route)
 if "#PageList1,#Profile1{display:none!important}" not in raw:fail("PageList1/Profile1 should be hidden, not deleted")
 for u in ("https://www.trttvoyage.com/","https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M","https://t.me/trttnews24bd","https://buymeacoffee.com/engrtaher20"):
  if u not in raw:fail("Verified public footer URL missing: "+u)
 for path in ("blogger/theme/archive/TRTT-Voyage-Diamond-Horizon-before-command-center-20261128.xml","blogger/theme/reference/TRTT-Voyage-Generation-2-ULTIMATE-source.xml"):
  f=ROOT/path
  if not f.is_file():fail("Theme archive missing: "+path)
  try:ar=ET.fromstring(f.read_text(encoding="utf-8"))
  except ET.ParseError as e:fail("Theme archive malformed: "+str(e))
  if {w.attrib.get("id","") for w in ar.findall(".//"+B+"widget")}!=set(ids):fail("Theme archive widget IDs differ: "+path)

 print("PASS: XML, 20 widget IDs, six-item menu, Blog1, homepage isolation, Dark/Light control, four discovery cards, archives, footer privacy, affiliate catalogs and seven pages.")
if __name__=="__main__":main()
