#!/usr/bin/env python3
"""Create one verified TRTT Voyage Blogger DRAFT. Never publishes or sends Telegram."""
import argparse,os,re,sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
SITE="https://trttvoyage.com"
TAGS={"article","header","footer","main","section","div","span","p","h1","h2","h3","h4","h5","h6","ul","ol","li","strong","em","b","i","blockquote","a","img","figure","figcaption","br","hr","table","thead","tbody","tr","th","td","caption","sup","sub","small","code","pre","dl","dt","dd"}
ATTRS={"class","id","href","src","alt","title","rel","target","width","height","loading","aria-label","role","style"}
class Inspect(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.errors=[];self.title=[];self.in_h1=False;self.h1=0;self.h2=0;self.images=0
 def handle_starttag(self,tag,attrs):
  tag=tag.lower()
  if tag not in TAGS:self.errors.append("Disallowed tag: "+tag);return
  a={str(k).lower():(v or "") for k,v in attrs}
  if tag=="h1":self.h1+=1;self.in_h1=True
  if tag=="h2":self.h2+=1
  if tag=="img":
   self.images+=1
   if not a.get("alt","").strip() or not a.get("src","").strip():self.errors.append("Image needs HTTPS source and descriptive alt text.")
  for k,v in a.items():
   if k.startswith("on") or k not in ATTRS:self.errors.append("Disallowed attribute: "+k)
   if k=="style" and re.search(r"url\s*\(|expression\s*\(|@import|javascript:|behavior\s*:|-moz-binding",v,re.I):self.errors.append("Unsafe inline CSS.")
   if k in {"href","src"}:
    u=urlparse(v.strip())
    if u.scheme!="https" or not u.netloc:self.errors.append("Only absolute HTTPS href/src URLs are allowed.")
   if k=="target" and v=="_blank" and not {"noopener","noreferrer"}.issubset(set(a.get("rel","").lower().split())):self.errors.append("target=_blank requires rel noopener noreferrer.")
   if k=="href" and re.search(r"(?:tpo\.lv|tp\.media|amzn\.to)",v,re.I) and not {"sponsored","nofollow","noopener","noreferrer"}.issubset(set(a.get("rel","").lower().split())):self.errors.append("Affiliate link rel attributes missing.")
 def handle_endtag(self,tag):
  if tag.lower()=="h1":self.in_h1=False
 def handle_data(self,data):
  if self.in_h1:self.title.append(data)
def validate(path):
 p=Path(path)
 if p.suffix.lower()!=".html" or p.parent.as_posix()!="blog/drafts":raise RuntimeError("Only HTML files directly under blog/drafts/ are allowed.")
 if not p.is_file():raise RuntimeError("Draft file does not exist.")
 content=p.read_text(encoding="utf-8")
 if len(content)<1800:raise RuntimeError("Article is too short.")
 if "787950" not in content or SITE not in content:raise RuntimeError("TRTT marker 787950 and official website link are required.")
 low=content.lower()
 if re.search(r"(?:tpo\.lv|tp\.media|amzn\.to)",low) and not re.search(r"affiliate disclosure|affiliate links",low):raise RuntimeError("Affiliate disclosure missing.")
 parser=Inspect();parser.feed(content);parser.close()
 if parser.errors:raise RuntimeError("; ".join(parser.errors[:12]))
 title=" ".join("".join(parser.title).split())
 if parser.h1!=1 or not title or len(title)>300:raise RuntimeError("Exactly one non-empty H1 (max 300 chars) required.")
 if parser.h2<6:raise RuntimeError("At least six H2 sections required (five sections plus FAQ).")
 if parser.images<1:raise RuntimeError("At least one real HTTPS article image with descriptive alt text required.")
 if re.search(r"(?:placeholder|replace[-_ ]?me|example\.com/.*\.(?:jpg|png|webp))",content,re.I):raise RuntimeError("Placeholder image/content detected.")
 return title,content
def api():
 from google.oauth2.credentials import Credentials
 from googleapiclient.discovery import build
 keys=("BLOGGER_BLOG_ID","BLOGGER_CLIENT_ID","BLOGGER_CLIENT_SECRET","BLOGGER_REFRESH_TOKEN")
 missing=[k for k in keys if not os.environ.get(k,"").strip()]
 if missing:raise RuntimeError("Missing GitHub Actions Secret(s): "+", ".join(missing))
 c=Credentials(token=None,refresh_token=os.environ["BLOGGER_REFRESH_TOKEN"],token_uri="https://oauth2.googleapis.com/token",client_id=os.environ["BLOGGER_CLIENT_ID"],client_secret=os.environ["BLOGGER_CLIENT_SECRET"],scopes=["https://www.googleapis.com/auth/blogger"])
 return build("blogger","v3",credentials=c,cache_discovery=False)
def create(path):
 title,content=validate(path);blog_id=os.environ["BLOGGER_BLOG_ID"].strip();service=api()
 blog=service.blogs().get(blogId=blog_id).execute(num_retries=5)
 if urlparse(str(blog.get("url",""))).hostname not in {"trttvoyage.blogspot.com","trttvoyage.com","www.trttvoyage.com"}:raise RuntimeError("Configured blog is not an approved TRTT Voyage destination.")
 token=None;existing=None
 for _ in range(20):
  args={"blogId":blog_id,"maxResults":100,"status":["LIVE","DRAFT"],"view":"ADMIN"}
  if token:args["pageToken"]=token
  page=service.posts().list(**args).execute(num_retries=5)
  existing=next((x for x in page.get("items",[]) if x.get("title")==title),None)
  if existing:break
  token=page.get("nextPageToken")
  if not token:break
 else:raise RuntimeError("Duplicate scan exceeded 20 pages.")
 if existing:
  if str(existing.get("status","")).upper()!="DRAFT":raise RuntimeError("Matching title is not a DRAFT; no changes made.")
  if existing.get("content")!=content:raise RuntimeError("Matching DRAFT differs; refusing overwrite.")
  post_id=str(existing.get("id","")).strip()
 else:
  made=service.posts().insert(blogId=blog_id,isDraft=True,body={"kind":"blogger#post","title":title,"content":content}).execute(num_retries=5);post_id=str(made.get("id","")).strip()
 if not post_id:raise RuntimeError("Blogger returned no post ID.")
 saved=service.posts().get(blogId=blog_id,postId=post_id,view="ADMIN").execute(num_retries=5)
 if str(saved.get("id",""))!=post_id or str(saved.get("status","")).upper()!="DRAFT" or saved.get("title")!=title or saved.get("content")!=content:raise RuntimeError("Blogger DRAFT read-back verification failed.")
 return post_id
def main():
 p=argparse.ArgumentParser();p.add_argument("--validate-only",action="store_true");p.add_argument("path");a=p.parse_args()
 if a.validate_only:validate(a.path);print("PASS: HTML validated; Blogger write=NO; publish=NO");return 0
 post_id=create(a.path);print(f"PASS: Blogger DRAFT verified; post_id={post_id}; publish=NO; Telegram=NO");return 0
if __name__=="__main__":
 try:raise SystemExit(main())
 except Exception as e:print(f"FAIL: {type(e).__name__}: {e}",file=sys.stderr);raise SystemExit(1)
