#!/usr/bin/env python3
"""Builds the translated pages from the English ones.

  python3 tools/translate.py          write one folder per language
  python3 tools/translate.py --list   list every English text, numbered

English is the source: change it first, then tools/<language>.json, then run this.
A text without a translation stops the build. Standard library only.
"""
import base64, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "story.html", "support.html", "parents.html", "privacy.html"]
LANGUAGES = {"en": "English", "cs": "Čeština", "de": "Deutsch", "es": "Español", "fr": "Français", "it": "Italiano",
             "nb": "Norsk", "pt": "Português (Brasil)", "ro": "Română", "tr": "Türkçe", "ja": "日本語"}
SITE = "https://oakwit.github.io/"
BLOCK = "title|h1|h2|h3|p|li|legend|button|label|output"
TEXT = re.compile(rf"<({BLOCK})\b[^>]*>((?:(?!</?(?:{BLOCK}|ul|div|input|img)\b).)*?)</\1>", re.S)
LINK = re.compile(r"<nav.*?</nav>", re.S)
ATTRIBUTE = re.compile(r'(?:\balt|aria-label|name="description" content)="([^"]+)"')
LABEL = re.compile(r'<input type="radio"[^>]*>(?:<span>)?([^<]+)')
SCRIPT = re.compile(r'"((?:Seedling|Sprout|Sapling|Young oak|Oak|Mighty oak|Ancient oak|Your first day|Oakwit: [^"]+))"|`((?:After|Paper-cut)[^`]+)`|(\$\{stage > 3 \? "-" )')


def texts(html):
    """Every text a visitor reads, as (start, end) in the page."""
    found = [m.span(2) for m in TEXT.finditer(html)]
    for nav in LINK.finditer(html):
        found += [(nav.start() + m.start(1), nav.start() + m.end(1)) for m in re.finditer(r"<a [^>]*>([^<]+)</a>", nav[0]) if "hreflang" not in m[0]]
    found += [m.span(1) for m in ATTRIBUTE.finditer(html)] + [m.span(1) for m in LABEL.finditer(html)]
    found += [m.span(1) if m[1] else m.span(2) for m in SCRIPT.finditer(html) if m[1] or m[2]]
    found = sorted({s for s in found if re.search(r"[A-Za-z]{2}", re.sub(r"<[^>]+>", "", html[slice(*s)]))})
    return [s for i, s in enumerate(found) if i == 0 or s[0] >= found[i - 1][1]]


def menu(page, language):
    """Language links, and the tags that tell search engines about them."""
    up = "" if language == "en" else "../"
    links = "\n".join(
        f'          <a href="{up}{"" if code == "en" else code + "/"}{page}" lang="{code}" hreflang="{code}"{" aria-current=" + chr(34) + "true" + chr(34) if code == language else ""}>{name}</a>'
        for code, name in LANGUAGES.items())
    head = "\n".join(
        f'  <link rel="alternate" hreflang="{code}" href="{SITE}{"" if code == "en" else code + "/"}{"" if page == "index.html" else page}">'
        for code in LANGUAGES)
    return links, head


def with_policy(html):
    """Tells the browser to load only this site's own files and run only the scripts written on the page."""
    scripts = "".join(f" 'sha256-{base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()}'" for s in re.findall(r"<script>(.*?)</script>", html, re.S))
    policy = f"default-src 'none'; img-src 'self'; style-src 'self' 'unsafe-inline'; script-src{scripts or " 'none'"}; base-uri 'none'; form-action 'none'"
    html = re.sub(r' *<meta http-equiv="Content-Security-Policy"[^>]*>\n', "", html)
    return html.replace('<meta charset="utf-8">\n', f'<meta charset="utf-8">\n  <meta http-equiv="Content-Security-Policy" content="{policy}">\n', 1)


def with_menu(html, page, language):
    links, head = menu(page, language)
    html = re.sub(r"(<!-- languages -->\n).*?( *<!-- /languages -->)", lambda m: m[1] + links + "\n" + m[2], html, flags=re.S)
    return re.sub(r"(<!-- alternates -->\n).*?( *<!-- /alternates -->)", lambda m: m[1] + head + "\n" + m[2], html, flags=re.S)


def main():
    sources = {page: (ROOT / page).read_text() for page in PAGES}
    english = list(dict.fromkeys(html[slice(*s)] for html in sources.values() for s in texts(html)))
    if "--list" in sys.argv:
        for number, text in enumerate(english):
            print(number, text)
        return
    for page, html in sources.items():
        (ROOT / page).write_text(with_policy(with_menu(html, page, "en")))
    for language in list(LANGUAGES)[1:]:
        words = json.loads((ROOT / "tools" / f"{language}.json").read_text())
        missing, unused = [t for t in english if t not in words], [t for t in words if t not in english]
        if missing or unused:
            sys.exit(f"{language}: no translation for {missing}\nnot on any page: {unused}")
        (ROOT / language).mkdir(exist_ok=True)
        for page, html in sources.items():
            for start, end in reversed(texts(html)):
                html = html[:start] + words[html[start:end]] + html[end:]
            html = html.replace('<html lang="en">', f'<html lang="{language}">')
            html = re.sub(r'(src|href)="(img/|style\.css)', r'\1="../\2', html).replace("`img/", "`../img/")
            for name in ("screen-today", "screen-games"):
                html = html.replace(f"img/{name}.webp", f"img/{name}-{language}.webp")
            (ROOT / language / page).write_text(with_policy(with_menu(html, page, language)))


main()
