"""Explicit draft-only WordPress publishing helper; not invoked by agent."""
import os
import requests

def create_draft(title, content, excerpt="", slug=""):
    response = requests.post(
        "https://masports.ir/wp-json/wp/v2/posts",
        auth=(os.environ["WP_USER"], os.environ["WP_APP_PASSWORD"]),
        json={"title": title, "content": content, "excerpt": excerpt,
              "slug": slug, "status": "draft"},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["id"]
