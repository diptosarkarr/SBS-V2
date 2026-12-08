"""Local preview of the WordPress page fragments in this repo.

    python scripts/preview_server.py [port]        (default 8421)

  /                   home page (home-body.html)
  /<slug>/            <slug>.html, e.g. /december-deals/, /cybersecurity-email-backup/, /local-seo-services/
  /_pages             list of every page
  /wp-content/...     the file from images/ when there is one, otherwise a redirect to the live site

Each page is served as header.html + the page + footer.html, the way WordPress assembles it. The pricing
shortcode [sbs_pricing_cards ...] is expanded the way the plugin does it: the order system's endpoint is
fetched (cached for a minute) and its style, markup and tier-dropdown script are placed inline (variants="dropdown"
is passed on). Popup shortcodes are dropped.
Nothing is written to disk.
"""
import html
import http.server
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
LIVE = "https://sitesbysara.com"
CARDS = "https://order.sitesbysara.com/configure/pricing-cards?"
CARD_TTL_SECONDS = 60
HOME = "home-body"

_card_cache: dict[str, tuple[float, str]] = {}


def read(name: str) -> str:
    return (ROOT / f"{name}.html").read_text(encoding="utf-8").replace("\r\n", "\n")


def expand_cards(match: re.Match) -> str:
    """What the pricing plugin renders inline: the endpoint's <style> and its .pc-wrap markup (no <body>/<script>)."""
    attrs = dict(re.findall(r'(\w+)="([^"]*)"', html.unescape(match.group(1))))
    query = {key: attrs[key] for key in ("ids", "category", "title", "variants") if key in attrs}
    url = CARDS + urllib.parse.urlencode(query, safe=",")
    cached = _card_cache.get(url)
    if cached and time.time() - cached[0] < CARD_TTL_SECONDS:
        return cached[1]
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        body = urllib.request.urlopen(request, timeout=30).read().decode("utf-8", "ignore")
        css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", body, re.S))
        css = re.sub(r"(?<![\w-])body\{[^}]*\}", "", css)
        inner = re.search(r"<body[^>]*>(.*?)<script", body, re.S).group(1)
        picker = "".join(f"<script>{js}</script>" for js in re.findall(r"<script[^>]*>(.*?)</script>", body, re.S)
                         if "pc-select" in js)  # the tier dropdown; the iframe height reporter stays out
        rendered = f"<style>{css}</style>{inner}{picker}"
    except Exception as error:  # the preview still opens without the cards
        return f"<p style='padding:24px;color:#b3261e'>Pricing cards could not be loaded ({html.escape(str(error))}).</p>"
    _card_cache[url] = (time.time(), rendered)
    return rendered


def assemble(page: str) -> str:
    body = read(page)
    body = re.sub(r"\[/?sg_popup[^\]]*\]", "", body)
    body = re.sub(r"\[sbs_pricing_cards\b([^\]]*)\]", expand_cards, body)
    return ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Preview: {html.escape(page)}</title></head><body style='margin:0'>"
            + read("header") + body + read("footer") + "</body></html>")


def local_image(path: str) -> Path | None:
    name = Path(urllib.parse.unquote(path.split("?")[0])).name
    for candidate in (name, re.sub(r"-1(\.\w+)$", r" (1)\1", name), re.sub(r"-scaled(\.\w+)$", r"\1", name)):
        found = IMAGES / candidate
        if found.is_file():
            return found
    return None


CONTENT_TYPES = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                 ".svg": "image/svg+xml", ".gif": "image/gif", ".ico": "image/x-icon"}


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, status: int, body: bytes, content_type: str, headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802 (http.server API)
        path = urllib.parse.urlparse(self.path).path
        if path.startswith("/wp-content/"):
            found = local_image(path)
            if found:
                return self.send(200, found.read_bytes(), CONTENT_TYPES.get(found.suffix.lower(), "application/octet-stream"))
            return self.send(302, b"", "text/plain", {"Location": LIVE + self.path})
        if path == "/_pages":
            names = sorted(p.stem for p in ROOT.glob("*.html") if p.stem not in ("header", "footer", HOME))
            links = "".join(f"<li><a href='/{n}/'>/{n}/</a></li>" for n in names)
            page = f"<!doctype html><meta charset='utf-8'><title>Pages</title><h1>Pages</h1><p><a href='/'>/ (home)</a></p><ul>{links}</ul>"
            return self.send(200, page.encode(), "text/html; charset=utf-8")
        slug = path.strip("/")
        page = HOME if slug in ("", "home") else slug
        if re.fullmatch(r"[A-Za-z0-9_-]+", page) and page not in ("header", "footer") and (ROOT / f"{page}.html").is_file():
            return self.send(200, assemble(page).encode("utf-8"), "text/html; charset=utf-8")
        self.send(404, b"Not a page in this repo. See /_pages", "text/plain; charset=utf-8")

    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8421
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Preview on http://localhost:{port}/  (pages: /_pages)", flush=True)
    server.serve_forever()
