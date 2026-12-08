#!/usr/bin/env python3
"""Publish glossary.md to Confluence with working in-page links.

Plain md2cf publishes <a name="cph"></a> and <a href="#cph"> as ordinary HTML, which
Confluence Cloud doesn't treat as anchors, so the links do nothing. This script
converts the page with md2cf, then swaps those for Confluence's own storage format:
  <a name="cph"></a>    -> anchor macro named "cph"
  <a href="#cph">CPH</a> -> <ac:link ac:anchor="cph"> link to that anchor
and updates the existing page.

Settings come from environment variables (set them from your repo secrets):
  CONFLUENCE_HOST      e.g. https://yoursite.atlassian.net/wiki/rest/api  (same as md2cf --host)
  CONFLUENCE_USERNAME  the account email                                   (same as md2cf --username)
  CONFLUENCE_PASSWORD  the API token                                       (same as md2cf --password)
  CONFLUENCE_PAGE_ID   e.g. 6655411854

Usage:
  python scripts/publish_confluence.py glossary.md            # publish
  python scripts/publish_confluence.py glossary.md --dry-run  # print the storage format only
"""
import html
import os
import re
import sys

from md2cf.api import MinimalConfluence
from md2cf.document import parse_page

ANCHOR = re.compile(r'<a name="([a-z0-9-]+)"></a>')
LINK = re.compile(r'<a href="#([a-z0-9-]+)">(.*?)</a>', re.DOTALL)


def anchor_macro(m):
    return ('<ac:structured-macro ac:name="anchor"><ac:parameter ac:name="">'
            f'{m.group(1)}</ac:parameter></ac:structured-macro>')


def anchor_link(m):
    text = html.unescape(m.group(2)).replace("]]>", "]]]]><![CDATA[>")
    return (f'<ac:link ac:anchor="{m.group(1)}"><ac:plain-text-link-body>'
            f'<![CDATA[{text}]]></ac:plain-text-link-body></ac:link>')


def to_storage(markdown_text):
    body = parse_page(markdown_text.splitlines(keepends=True)).body
    body = ANCHOR.sub(anchor_macro, body)
    return LINK.sub(anchor_link, body)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    with open(args[0], encoding="utf-8") as f:
        body = to_storage(f.read())
    if "--dry-run" in args:
        print(body)
        return
    env = {k: os.environ.get(k) for k in
           ("CONFLUENCE_HOST", "CONFLUENCE_USERNAME", "CONFLUENCE_PASSWORD", "CONFLUENCE_PAGE_ID")}
    missing = [k for k, v in env.items() if not v]
    if missing:
        sys.exit("Missing settings: " + ", ".join(missing))
    confluence = MinimalConfluence(host=env["CONFLUENCE_HOST"],
                                   username=env["CONFLUENCE_USERNAME"],
                                   password=env["CONFLUENCE_PASSWORD"])
    page = confluence.get_page(page_id=env["CONFLUENCE_PAGE_ID"])
    confluence.update_page(page, body, update_message="Published from GitHub (glossary.md)")
    print(f"Updated Confluence page {page.id}: {page.title}")


if __name__ == "__main__":
    main()
