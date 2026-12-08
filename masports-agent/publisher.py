import os
import requests

def create_draft(article, cover):
    base = "https://masports.ir/wp-json/wp/v2/"
    auth = (os.environ["WP_USER"], os.environ["WP_APP_PASSWORD"])
    with open(cover, "rb") as f:
        res = requests.post(base+"media", auth=auth, files={"file":("masports-cover.png",f,"image/png")}, data={"alt_text":article["title"]}, timeout=90)
    res.raise_for_status()
    media = res.json()["id"]
    payload = {k:article[k] for k in ("title","content","excerpt","slug")}
    payload.update(status="draft", featured_media=media)
    res = requests.post(base+"posts",auth=auth,json=payload,timeout=60)
    res.raise_for_status()
    post = res.json()
    if post.get("status") != "draft":
        raise RuntimeError("Unexpected post status")
    meta = {"rank_math_title":article["title"],"rank_math_description":article["meta_description"],"rank_math_focus_keyword":article["focus_keyword"]}
    try:
        update = requests.post(base+"posts/"+str(post["id"]),auth=auth,json={"meta":meta},timeout=30)
        update.raise_for_status()
        saved = update.json().get("meta",{})
        print("Rank Math verified:", all(saved.get(k)==v for k,v in meta.items()))
    except requests.RequestException:
        print("Rank Math REST metadata unavailable")
    return post["id"]
