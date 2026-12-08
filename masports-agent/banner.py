from html import escape
from urllib.parse import urlparse

def insert_banner(html, image_url):
    u = urlparse(image_url)
    if u.scheme != "https" or u.hostname not in ("masports.ir", "www.masports.ir", "assistantcoach.ir"):
        raise ValueError("Approved hosted original banner required")
    parts = html.split("</p>")
    if len(parts) < 3:
        raise ValueError("Article needs paragraphs")
    midpoint = len(parts)//2
    banner = '<p>برای مدیریت دیجیتال شاگردان، ابزار کمک مربی را بررسی کنید.</p><p><a href="https://assistantcoach.ir/"><img src="'+escape(image_url, quote=True)+'" alt="کمک مربی"></a></p>'
    return "</p>".join(parts[:midpoint])+"</p>"+banner+"</p>".join(parts[midpoint:])
