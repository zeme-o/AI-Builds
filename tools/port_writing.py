#!/usr/bin/env python3
"""Turn Prompt Desk (the claude.ai artifact) into the dashboard's Writing app.

    python3 tools/port_writing.py PROMPT_DESK_INDEX_HTML   # writes dashboard/apps/writing/index.html
    python3 tools/csp.py                                     # then refresh the CSP hashes

The conversion is mechanical, so running it twice on the same input gives the same file:
  - adds the shared storage script (aib-store.js), which gives the page the same
    window.claude.use(...) interface it has on claude.ai
  - swaps Google Fonts and the cdnjs JSZip for the copies served from this site
  - renames the page "Writing"
Exit 2 if the input doesn't look like Prompt Desk or still loads code from another site.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dashboard/apps/writing/index.html"
STORE = '<script src="../../shared/aib-store.js" data-app="writing" data-home="../../" data-title="Writing"></script>\n'


def fail(msg):
    print("port_writing: " + msg, file=sys.stderr)
    sys.exit(2)


def port(html):
    if "<title>Prompt Desk</title>" not in html or 'id="editor"' not in html:
        fail("input is not Prompt Desk's index.html")
    # The site's own CSP, referrer and robots tags are written by tools/csp.py; drop any copies.
    html = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?', "", html)
    html = re.sub(r'<meta name="(referrer|robots)"[^>]*>\n?', "", html)
    m = re.search(r'<meta charset="utf-8">\n?', html, re.I)
    if not m:
        fail("no <meta charset> found")
    line = m.group(0) if m.group(0).endswith("\n") else m.group(0) + "\n"
    html = html[: m.start()] + line + STORE + html[m.end():]
    html = html.replace("<title>Prompt Desk</title>", "<title>Writing</title>", 1)
    html = re.sub(r'<h1 class="brand">Prompt Desk', '<h1 class="brand">Writing', html, count=1)
    # The Material view (material.html) exists only on claude.ai; drop its link here.
    html = re.sub(r'\s*<a class="viewswitch" href="material\.html"[^>]*>[^<]*</a>', "", html, count=1)
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.g[^"]*"[^>]*>\n?', "", html)
    html = re.sub(r'<link href="https://fonts\.googleapis\.com/[^"]*" rel="stylesheet">',
                  '<link rel="stylesheet" href="../../vendor/fonts/desk-fonts.css">', html)
    html = html.replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>',
                        '<script src="../../vendor/js/jszip-3.10.1.min.js"></script>')
    # Anything still loaded from another site would be blocked by the CSP: refuse rather than ship a broken page.
    ext = re.findall(r'<(?:script|link)[^>]+(?:src|href)="https?://[^"]+"', html)
    if ext:
        fail("still loads from another site: " + "; ".join(ext))
    return html


def main():
    if len(sys.argv) != 2:
        fail("usage: port_writing.py PROMPT_DESK_INDEX_HTML")
    src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    new = port(src)
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    OUT.write_text(new, encoding="utf-8")
    print("Writing app written from Prompt Desk")


if __name__ == "__main__":
    main()
