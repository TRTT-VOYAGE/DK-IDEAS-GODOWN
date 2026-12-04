import json,subprocess,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B="{http://www.google.com/2005/gml/b}"
class BlogPackageTests(unittest.TestCase):
 def test_travelpayout_catalog(self):
  d=json.loads((ROOT/"data/travelpayout-partners.json").read_text());self.assertEqual(len(d["partners"]),40);self.assertEqual(d["sourceInventory"]["excludedEntries"],3);self.assertFalse(any("gigsky" in (p["name"]+p["shortUrl"]).lower() for p in d["partners"]))
 def test_amazon_catalog(self):
  d=json.loads((ROOT/"data/amazon-picks.json").read_text());self.assertEqual(len(d["products"]),6);self.assertEqual(len({p["url"] for p in d["products"]}),6)
 def test_blog1_required_includables_and_share_disabled(self):
  root=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text())
  blog=root.find(".//"+B+"widget[@id='Blog1']")
  ids={x.attrib["id"] for x in blog.findall(B+"includable")}
  self.assertTrue({"main","post","postsLoop","comments","pagination","feedLinks","status-message","nextprev","postMetadataJSON","commentForm"}.issubset(ids))
  settings=blog.find(B+"widget-settings")
  vals={x.attrib.get("name"):(x.text or "").strip() for x in settings.findall(B+"widget-setting")}
  self.assertEqual(vals.get("showShareButtons"),"false")
 def test_theme_widget_ids(self):
  root=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text());ids=[x.attrib["id"] for x in root.findall(".//"+B+"widget")];self.assertEqual(len(ids),20);self.assertEqual(len(ids),len(set(ids)))
 def test_catalog_urls_are_rendered(self):
  t=(ROOT/"blogger/pages/travel-booking.html").read_text();a=(ROOT/"blogger/pages/amazon-picks.html").read_text()
  for p in json.loads((ROOT/"data/travelpayout-partners.json").read_text())["partners"]:self.assertIn(p["shortUrl"],t)
  for p in json.loads((ROOT/"data/amazon-picks.json").read_text())["products"]:self.assertIn(p["url"],a)
 def test_affiliate_rel_attributes(self):
  for f in ("travel-booking.html","amazon-picks.html"):
   raw=(ROOT/"blogger/pages"/f).read_text();self.assertIn('rel="sponsored nofollow noopener noreferrer" target="_blank"',raw)
 def test_static_pages_no_script(self):
  for f in (ROOT/"blogger/pages").glob("*.html"):
   raw=f.read_text().lower();self.assertNotIn("<script",raw);self.assertNotIn("onclick=",raw)
 def test_footer_excludes_unapproved_social_and_personal_data(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text().lower()
  for bad in ("facebook.com","linkedin.com/in/","+39","engrtaher2017@gmail.com"):self.assertNotIn(bad,raw)
 def test_draft_script_is_draft_only(self):
  raw=(ROOT/"scripts/create_blogger_html_draft.py").read_text();self.assertIn("isDraft=True",raw);self.assertNotIn("posts().publish",raw)
 def test_all_blogger_html_drafts_pass_offline_validation(self):
  script=ROOT/"scripts/create_blogger_html_draft.py"
  drafts=sorted((ROOT/"blog/drafts").glob("*.html"))
  self.assertTrue(drafts)
  for draft in drafts:
   result=subprocess.run([sys.executable,str(script),"--validate-only",str(draft.relative_to(ROOT))],cwd=ROOT,text=True,capture_output=True)
   self.assertEqual(result.returncode,0,msg=f"{draft.name}: {result.stdout} {result.stderr}")

 def test_command_center_six_item_menu_and_routes(self):
  root=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text())
  node=root.find(".//"+B+"widget[@id='LinkList74']/"+B+"widget-settings")
  values={x.attrib.get("name"):(x.text or "").strip() for x in node.findall(B+"widget-setting")}
  self.assertEqual([values.get(f"text-{i}") for i in range(6)],["Home","News","Travel","AI","Tools","About"])
  self.assertEqual(values.get("link-1"),"/search/label/TRTT%20News24BD")
  self.assertEqual(values.get("link-2"),"/search?q=travel")
 def test_homepage_personal_label_filter_is_scoped(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text()
  self.assertIn("data:view.isHomepage",raw);self.assertIn("data:post.labels any",raw);self.assertIn("trttPublicIndexPost",raw)
  for label in ("Diary","My dairy","My Dairy","THINKING ROOM","Thinking Room"):self.assertIn(label,raw)
 def test_legacy_news_label_chip_is_hidden_without_deleting_label(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text()
  self.assertIn('data:label.name != &quot;TRTT News24BD&quot;',raw);self.assertIn("data:label.url",raw)
 def test_dark_light_theme_toggle_is_accessible_and_persistent(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text()
  for token in ("id='trtt-theme-toggle'","aria-pressed='false'","aria-label='Toggle dark and light theme'","trtt-voyage-theme-mode","localStorage.setItem(storageKey, nextMode)","matchMedia('(prefers-color-scheme: dark)')"):self.assertIn(token,raw)
 def test_homepage_discovery_cards_and_footer_pages(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text();self.assertEqual(raw.count("class='trtt-discover-card'"),4)
  for route in ("/p/travel-booking.html","/p/amazon-picks.html","/p/privacy-policy.html","/p/disclaimer.html","/p/affiliate-disclosure.html","/p/contact-us.html"):self.assertIn(route,raw)
  for url in ("https://www.trttvoyage.com/","https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M","https://t.me/trttnews24bd","https://buymeacoffee.com/engrtaher20"):self.assertIn(url,raw)
 def test_theme_archives_are_valid_and_preserve_widget_ids(self):
  current=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text())
  current_ids={w.attrib["id"] for w in current.findall(".//"+B+"widget")}
  for rel in ("blogger/theme/archive/TRTT-Voyage-Diamond-Horizon-before-command-center-20261128.xml","blogger/theme/reference/TRTT-Voyage-Generation-2-ULTIMATE-source.xml"):
   ar=ET.fromstring((ROOT/rel).read_text());self.assertEqual({w.attrib["id"] for w in ar.findall(".//"+B+"widget")},current_ids)

if __name__=="__main__":unittest.main()
