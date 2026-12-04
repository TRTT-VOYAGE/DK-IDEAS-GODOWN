import os,tempfile,unittest
from pathlib import Path
from scripts.create_blogger_html_draft import validate
BASE='''<!-- TRTT MAGIC - 787950 LOCKED -->
<article>
<h1>How to Prepare a Responsible Travel Plan</h1>
<p>Read <a href="https://trttvoyage.com/">TRTT Voyage</a> before you begin.</p>
<figure><img src="https://cdn.example.org/travel-hero.jpg" alt="A passenger preparing a travel checklist" /></figure>
<h2>Set a realistic route</h2><p>Choose the order of destinations and allow enough time between connections.</p>
<h2>Check official requirements</h2><p>Confirm current entry, identity and travel requirements from official sources.</p>
<h2>Review transport terms</h2><p>Check baggage, changes, refunds and passenger details with the provider.</p>
<h2>Plan a practical budget</h2><p>Separate fixed costs from estimates and leave a contingency.</p>
<h2>Prepare documents safely</h2><p>Keep copies secure and avoid sharing sensitive documents in public channels.</p>
<h2>FAQ</h2><p>Confirm the latest details with the official provider before departure.</p>
<p>Affiliate disclosure: this article may include disclosed partner links.</p>
<a href="https://amzn.to/test123" rel="sponsored nofollow noopener noreferrer" target="_blank">Example affiliate destination for validator test</a>
</article>
'''
BASE += '<p>Planning detail for validation. </p>' * 100
class DraftValidationTests(unittest.TestCase):
 def run_file(self,content):
  tmp=tempfile.TemporaryDirectory(); old=os.getcwd(); os.chdir(tmp.name)
  p=Path("blog/drafts/article.html");p.parent.mkdir(parents=True);p.write_text(content,encoding="utf-8")
  return tmp,old,p
 def test_accepts_structured_draft(self):
  tmp,old,p=self.run_file(BASE)
  try:self.assertEqual(validate("blog/drafts/article.html")[0],"How to Prepare a Responsible Travel Plan")
  finally:os.chdir(old);tmp.cleanup()
 def test_rejects_missing_image(self):
  tmp,old,p=self.run_file(BASE.replace('<figure><img src="https://cdn.example.org/travel-hero.jpg" alt="A passenger preparing a travel checklist" /></figure>',''))
  try:
   with self.assertRaisesRegex(RuntimeError,"image"):validate("blog/drafts/article.html")
  finally:os.chdir(old);tmp.cleanup()
 def test_rejects_script_tag(self):
  tmp,old,p=self.run_file(BASE.replace("</article>","<script>alert(1)</script></article>"))
  try:
   with self.assertRaisesRegex(RuntimeError,"Disallowed tag"):validate("blog/drafts/article.html")
  finally:os.chdir(old);tmp.cleanup()
 def test_rejects_affiliate_link_without_required_rel(self):
  bad=BASE.replace('rel="sponsored nofollow noopener noreferrer" target="_blank"','')
  tmp,old,p=self.run_file(bad)
  try:
   with self.assertRaisesRegex(RuntimeError,"Affiliate link rel"):validate("blog/drafts/article.html")
  finally:os.chdir(old);tmp.cleanup()
if __name__=="__main__":unittest.main()
