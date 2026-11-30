#!/usr/bin/env python3
"""Fetch a public web URL and archive it as clean immutable Markdown under raw/."""

from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer", "aside", "form", "iframe"}
BLOCK_TAGS = {"p", "div", "section", "article", "main", "header", "br", "hr"}

BOT_OR_AUTH_MARKERS = (
    "verify you are human",
    "attention required! | cloudflare",
    "just a moment...",
    "cf-turnstile",
    "g-recaptcha",
    "hcaptcha",
    "subscribe to continue reading",
    "already a subscriber",
    "sign in to continue",
    "log in to continue",
    "enable cookies and reload",
)

JS_REQUIRED_MARKERS = (
    "you need to enable javascript to run this app",
    "please enable javascript",
    "javascript is required",
)


class HTMLToMarkdownParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.in_title = False
        self.title_parts: list[str] = []
        self.in_pre = False
        self.in_code = False
        self.in_a = False
        self.current_href = ""
        self.link_text_parts: list[str] = []
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        attr_map = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            level = int(tag[1])
            self.parts.append(f"\n\n{'#' * level} ")
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag == "blockquote":
            self.parts.append("\n\n> ")
        elif tag == "pre":
            self.in_pre = True
            self.parts.append("\n\n```\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = True
            self.parts.append("`")
        elif tag == "a":
            href = (attr_map.get("href") or "").strip()
            if href.startswith(("http://", "https://")):
                self.in_a = True
                self.current_href = href
                self.link_text_parts = []
        elif tag == "br":
            self.parts.append("\n")
        elif tag in BLOCK_TAGS:
            self.parts.append("\n\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth > 0:
            return

        if tag == "title":
            self.in_title = False
        elif tag == "pre":
            self.in_pre = False
            self.parts.append("\n```\n\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = False
            self.parts.append("`")
        elif tag == "a" and self.in_a:
            label = " ".join("".join(self.link_text_parts).split())
            if label:
                self.parts.append(f"[{label}]({self.current_href})")
            self.in_a = False
            self.current_href = ""
            self.link_text_parts = []
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6", "p", "blockquote"}:
            self.parts.append("\n\n")

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        if self.in_title:
            self.title_parts.append(data)
            return
        if self.in_a:
            self.link_text_parts.append(data)
            return
        if self.in_pre:
            self.parts.append(data)
        else:
            cleaned = re.sub(r"[ \t\r\n]+", " ", data)
            self.parts.append(cleaned)

    def get_title(self) -> str:
        return " ".join(html.unescape("".join(self.title_parts)).split())

    def get_markdown(self) -> str:
        raw = "".join(self.parts)
        lines = [line.rstrip() for line in raw.splitlines()]
        collapsed = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
        return collapsed


def slugify(text: str, max_len: int = 64) -> str:
    replacements = {
        "ä": "ae",
        "ö": "oe",
        "ü": "ue",
        "Ä": "ae",
        "Ö": "oe",
        "Ü": "ue",
        "ß": "ss",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-")
    slug = slug[:max_len].strip("-")
    return slug or "web-source"


def unique_target_path(out_dir: Path, date_prefix: str, slug: str) -> Path:
    base = out_dir / f"{date_prefix}-{slug}.md"
    if not base.exists():
        return base
    counter = 2
    while True:
        candidate = out_dir / f"{date_prefix}-{slug}-{counter}.md"
        if not candidate.exists():
            return candidate
        counter += 1


def detect_block_or_js(title: str, markdown: str, raw_html_lower: str) -> str | None:
    combined_lower = f"{title}\n{markdown[:4000]}".lower()
    for marker in BOT_OR_AUTH_MARKERS:
        if marker in combined_lower or marker in raw_html_lower[:8000]:
            return f"BLOCKED_AUTH_OR_BOT (marker: '{marker}')"
    if len(markdown) < 250:
        for marker in JS_REQUIRED_MARKERS:
            if marker in combined_lower or marker in raw_html_lower:
                return f"JS_REQUIRED (marker: '{marker}')"
        return f"JS_REQUIRED (extracted text too short: {len(markdown)} chars)"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch a public web URL and save clean immutable Markdown to raw/."
    )
    parser.add_argument("url", help="HTTP/HTTPS URL to fetch")
    parser.add_argument("--out-dir", default="raw", help="Target directory (default: raw)")
    parser.add_argument("--timeout", type=int, default=20, help="Timeout in seconds")
    args = parser.parse_args()

    url = args.url.strip()
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        print(f"STATUS=ERROR\nURL={url}\nREASON=Invalid HTTP/HTTPS URL")
        return 1

    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,text/plain,text/markdown;q=0.9,*/*;q=0.8",
            "Accept-Language": "de,en;q=0.9",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            status_code = getattr(resp, "status", 200)
            final_url = resp.geturl()
            content_type = (resp.headers.get("Content-Type") or "").lower()
            charset = resp.headers.get_content_charset() or "utf-8"
            raw_bytes = resp.read()
    except urllib.error.HTTPError as exc:
        if exc.code in {401, 403, 407, 429, 451}:
            print(f"STATUS=BLOCKED_AUTH_OR_BOT\nURL={url}\nREASON=HTTP {exc.code} {exc.reason}")
            return 2
        print(f"STATUS=ERROR\nURL={url}\nREASON=HTTP {exc.code} {exc.reason}")
        return 1
    except Exception as exc:
        print(f"STATUS=ERROR\nURL={url}\nREASON={exc}")
        return 1

    if "pdf" in content_type or "octet-stream" in content_type:
        print(
            f"STATUS=ERROR\nURL={final_url}\n"
            f"REASON=Binary content ({content_type}); download manually into raw/"
        )
        return 1

    decoded = raw_bytes.decode(charset, errors="replace")

    if "text/plain" in content_type or "text/markdown" in content_type:
        title = Path(parsed_url.path).stem or parsed_url.netloc
        markdown = decoded.strip()
    else:
        html_parser = HTMLToMarkdownParser()
        html_parser.feed(decoded)
        html_parser.close()
        title = html_parser.get_title() or parsed_url.netloc
        markdown = html_parser.get_markdown()
        issue = detect_block_or_js(title, markdown, decoded.lower())
        if issue is not None:
            status_label = issue.split(" ", 1)[0]
            print(f"STATUS={status_label}\nURL={final_url}\nTITLE={title}\nREASON={issue}")
            return 2 if status_label == "BLOCKED_AUTH_OR_BOT" else 3

    now = dt.datetime.now(dt.timezone.utc).astimezone()
    date_prefix = now.strftime("%Y-%m-%d")
    fetched_at = now.isoformat(timespec="seconds")

    slug_seed = title if title and title != parsed_url.netloc else f"{parsed_url.netloc}-{parsed_url.path}"
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = unique_target_path(out_dir, date_prefix, slugify(slug_seed))

    safe_title = title.replace('"', '\\"')
    doc = (
        "---\n"
        f'title: "{safe_title}"\n'
        f'source_url: "{final_url}"\n'
        f'fetched_at: "{fetched_at}"\n'
        f"http_status: {status_code}\n"
        "immutable: true\n"
        "---\n\n"
        f"# {title}\n\n"
        f"> **Original-URL:** {final_url}  \n"
        f"> **Abgerufen am:** {fetched_at}\n\n"
        f"{markdown}\n"
    )
    target.write_text(doc, encoding="utf-8")
    print(
        f"STATUS=OK\nURL={final_url}\nTITLE={title}\nFILE={target.as_posix()}\nCHARS={len(markdown)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
