"""
Respectful, bounded public-page reader for ETERNAL.

This retrieves only public HTTPS HTML pages, checks robots.txt before fetching, applies
strict size/time limits, blocks obvious private-network targets and extracts a limited
text view for human/model analysis. It does not bypass logins, paywalls, CAPTCHAs or
anti-bot controls. It does not claim that retrieval equals comprehension.
"""
from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser
import ipaddress
import socket
import urllib.error
import urllib.parse
import urllib.request
import hashlib

USER_AGENT = "ProjectETERNALResearchBot/0.1"
MAX_BYTES = 2_000_000
MAX_TEXT_CHARS = 18_000
TIMEOUT = 12

class PageExtractor(HTMLParser):
    DROP_TAGS = {"script", "style", "noscript", "svg", "canvas", "nav", "footer", "header", "aside", "form"}
    BLOCK_TAGS = {"p", "h1", "h2", "h3", "h4", "li", "blockquote", "article", "section"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.drop_depth = 0
        self.parts = []
        self.title_parts = []
        self.in_title = False
        self.meta = {}
        self.current_tag = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in self.DROP_TAGS:
            self.drop_depth += 1
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            key = (attrs.get("name") or attrs.get("property") or "").lower()
            value = attrs.get("content", "")
            if key in {"description", "og:description", "og:title", "author", "article:published_time"}:
                self.meta[key] = value
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")
        self.current_tag = tag

    def handle_endtag(self, tag):
        if tag in self.DROP_TAGS and self.drop_depth:
            self.drop_depth -= 1
        if tag == "title":
            self.in_title = False
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.drop_depth:
            return
        text = " ".join((data or "").split())
        if not text:
            return
        if self.in_title:
            self.title_parts.append(text)
        self.parts.append(text)

@dataclass
class ReadResult:
    ok: bool
    url: str
    title: str = ""
    description: str = ""
    text: str = ""
    sha256: str = ""
    content_type: str = ""
    reason: str = ""

def _public_host(hostname: str) -> bool:
    try:
        ip = ipaddress.ip_address(hostname)
        return ip.is_global
    except ValueError:
        pass
    try:
        results = socket.getaddrinfo(hostname, None, proto=socket.IPPROTO_TCP)
        addresses = {item[4][0] for item in results}
        return bool(addresses) and all(ipaddress.ip_address(addr).is_global for addr in addresses)
    except Exception:
        return False

def _safe_url(url: str) -> tuple[bool, str]:
    try:
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme.lower() != "https":
            return False, "Only public HTTPS pages are supported."
        if not parsed.hostname or parsed.username or parsed.password:
            return False, "URL must contain a public hostname and no embedded credentials."
        if parsed.port and parsed.port not in (443, 8443):
            return False, "Non-standard web ports are not permitted."
        if not _public_host(parsed.hostname):
            return False, "The hostname did not resolve exclusively to public IP addresses."
        return True, ""
    except Exception as exc:
        return False, f"Invalid URL: {exc}"

def _robots_allowed(url: str) -> tuple[bool, str]:
    parsed = urllib.parse.urlsplit(url)
    robots_url = f"https://{parsed.netloc}/robots.txt"
    request = urllib.request.Request(robots_url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            data = response.read(256_000).decode("utf-8", errors="replace")
        from urllib.robotparser import RobotFileParser
        parser = RobotFileParser()
        parser.set_url(robots_url)
        parser.parse(data.splitlines())
        if not parser.can_fetch(USER_AGENT, url):
            return False, "robots.txt disallows this page for ETERNAL."
        return True, ""
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return True, "No robots.txt was found; proceeding with conservative limits."
        return False, f"robots.txt check returned HTTP {exc.code}; fail-closed."
    except Exception as exc:
        return False, f"Could not verify robots.txt ({type(exc).__name__}); fail-closed."

def read_public_page(url: str) -> ReadResult:
    ok, reason = _safe_url(url)
    if not ok:
        return ReadResult(False, url, reason=reason)
    allowed, reason = _robots_allowed(url)
    if not allowed:
        return ReadResult(False, url, reason=reason)
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml;q=0.9"
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            final_url = response.geturl()
            safe_final, final_reason = _safe_url(final_url)
            if not safe_final:
                return ReadResult(False, final_url, reason="Redirect blocked: " + final_reason)
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type.lower() and "application/xhtml+xml" not in content_type.lower():
                return ReadResult(False, final_url, content_type=content_type,
                                  reason="Only HTML/XHTML is supported by the initial reader.")
            raw = response.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES:
                return ReadResult(False, final_url, content_type=content_type,
                                  reason="Page exceeded the 2 MB download limit.")
            charset = response.headers.get_content_charset() or "utf-8"
        html_doc = raw.decode(charset, errors="replace")
        parser = PageExtractor()
        parser.feed(html_doc)
        text = "\n".join(" ".join(parser.parts).split())
        # Restore light paragraph separation using the headings and block separators.
        text = " ".join(parser.parts)
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
        text = text[:MAX_TEXT_CHARS]
        title = " ".join(parser.title_parts).strip() or parser.meta.get("og:title", "")
        description = parser.meta.get("description") or parser.meta.get("og:description", "")
        if len(text) < 250:
            return ReadResult(False, final_url, title, description, text,
                              hashlib.sha256(raw).hexdigest(), content_type,
                              "Too little readable page text was extracted.")
        return ReadResult(True, final_url, title[:500], description[:1000], text,
                          hashlib.sha256(raw).hexdigest(), content_type, reason)
    except Exception as exc:
        return ReadResult(False, url, reason=f"Page fetch failed: {type(exc).__name__}: {exc}")