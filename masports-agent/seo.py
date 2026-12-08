import re

def validate(article):
    required = ("title", "slug", "excerpt", "meta_description", "focus_keyword", "content")
    missing = [k for k in required if not isinstance(article.get(k), str) or not article[k].strip()]
    if missing:
        raise ValueError("Missing fields: "+", ".join(missing))
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", article["slug"]):
        raise ValueError("Use an ASCII hyphenated slug")
    return article
