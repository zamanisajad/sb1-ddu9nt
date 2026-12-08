import requests

def internal_links():
    response = requests.get("https://masports.ir/wp-json/wp/v2/posts", params={"per_page": 30, "_fields": "title,link"}, timeout=30)
    response.raise_for_status()
    return [{"title": p["title"]["rendered"], "url": p["link"]} for p in response.json()]

def research(client, model, topic):
    result = client.responses.create(model=model, tools=[{"type":"web_search"}], input="Research this topic using authoritative Iranian and international sources. Return evidence, limitations and source URLs; do not invent citations. Topic: "+topic)
    return result.output_text
