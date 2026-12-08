#!/usr/bin/env python3
"""Sort glossary.md into A to Z sections and link terms that have their own entry.

Usage:
  python scripts/link_terms.py glossary.md            # rewrite the file in place
  python scripts/link_terms.py glossary.md --check    # exit 1 if the file needs updating

What it does (and nothing else):
  * keeps everything above the first section heading (title and intro) as it is
  * collects every entry line ("- **Term**: description"), from anywhere below that
  * sorts entries A to Z under "### A", "### B" ... with a letter bar at the top
  * gives each entry an anchor (<a name="slug"></a>) so other entries can link to it
  * links the first mention of another entry's term in each description
  * adds a "Back to top" link after each letter section
  * adds a "Last updated" date (last commit that changed the file) and a
    "Suggest a change" link to a new GitHub issue in this repository
It never changes wording. Re-running it gives the same result, so new entries can be
added anywhere (for example at the bottom) and the script puts them in place.
"""
import datetime
import os
import re
import subprocess
import sys

ENTRY = re.compile(r'^- (?:<a name="[^"]*"></a>)?\*\*(?P<term>.+?)\*\*:\s?(?P<desc>.*)$')
LETTER_BAR = re.compile(r'^(<a name="top"></a>)?\[?A\]?(\(#a\))? · ')
META = re.compile(r'^_Last updated: (?P<date>[^_·]+?)(?: · \[Suggest a change\]\((?P<url>[^)]+)\))?_$')
BACK_TO_TOP = "[Back to top](#top)"
ISSUE_TEMPLATE = "glossary-change.md"
OUR_LINK = re.compile(r'\[([^\]]+)\]\(#[a-z0-9-]+\)')

# Terms too common or too generic to link (they'd link in nearly every entry or the wrong sense).
NO_LINK_ALIASES = {"Animal", "Application", "Owner", "inspection", "restriction"}
# Plain-term aliases matched only with the exact capitalisation shown.
CASE_SENSITIVE = {"Lost", "Stolen", "Found", "Purpose", "Usage", "Marker"}


SENTENCE_WORDS = {"The", "A", "An", "In", "Its", "This", "Our", "Each", "Every", "See", "Not", "No", "One", "Any"}


def slug(term):
    """Anchor id from the term's first name, e.g. 'NOR / NoR' -> 'nor', 'Mark (Herd Mark / Flock Mark)' -> 'mark'."""
    s = re.sub(r"\s*\([^)]*\)", "", term).split(" / ")[0].lower()
    s = re.sub(r"[^a-z0-9 -]", "", s)
    return re.sub(r"[ -]+", "-", s.strip()).strip("-")


def is_acronym(alias):
    return bool(re.fullmatch(r"[A-Za-z0-9&.]+", alias)) and sum(c.isupper() for c in alias) >= 2 or alias in {"S3"}


def aliases(term):
    t = term.replace("(?)", "").strip()
    paren = re.search(r"\(([^)]*)\)", t)
    head = re.sub(r"\s*\([^)]*\)", "", t).strip()
    parts = [p.strip() for p in head.split(" / ")]
    if paren:
        inner = paren.group(1)
        if inner.startswith("now "):
            parts.append(inner[4:])
        elif "/" in inner:  # e.g. Mark (Herd Mark / Flock Mark)
            parts += [p.strip() for p in inner.split(" / ")]
    out = []
    for p in parts:
        if " vs " in p or not p or p in NO_LINK_ALIASES:
            continue
        if p.endswith(" markers"):
            p = p[: -len(" markers")]
        out.append(p)
    return out


def build_patterns(entries):
    pats = []  # (alias length, compiled regex, target slug, is_plain)
    for term, _ in entries:
        target = slug(term)
        for a in aliases(term):
            esc = re.escape(a)
            if is_acronym(a):
                rx = re.compile(r"(?<![\w-])" + esc + r"(?![\w-])")
                plain = False
            else:
                plural = "s?" if " " not in a else ""
                if " " in a:
                    rx = re.compile(r"(?<![\w-])" + esc + r"(?![\w-])", re.IGNORECASE)
                elif a in CASE_SENSITIVE:
                    rx = re.compile(r"(?<![\w-])" + esc + plural + r"(?![\w-])")
                else:
                    first = "[" + a[0].upper() + a[0].lower() + "]"
                    rx = re.compile(r"(?<![\w-])" + first + re.escape(a[1:]) + plural + r"(?![\w-])")
                plain = True
            pats.append((len(a), rx, target, plain))
    pats.sort(key=lambda p: -p[0])  # longest alias first, so "CTS Online" beats "CTS"
    return pats


def capitalised_neighbour(text, start, end):
    """True if the match sits inside a longer Capitalised Name (e.g. 'Registration Holding')."""
    after = re.match(r" ([A-Z][a-z]+)", text[end:])
    before = re.search(r"([A-Z][a-z]+) $", text[:start])
    if before and before.group(1) in SENTENCE_WORDS:
        before = None
    return bool(after or before)


def link_description(desc, own_slug, pats):
    desc = OUR_LINK.sub(r"\1", desc)  # drop links we made before, then redo them
    # Protect bold text, existing links and inline code from linking.
    protected = [(m.start(), m.end()) for m in re.finditer(r"\*\*.+?\*\*|\[[^\]]*\]\([^)]*\)|`[^`]*`", desc)]
    taken = list(protected)
    linked = {own_slug}
    found = []
    for _, rx, target, plain in pats:
        if target in linked:
            continue
        for m in rx.finditer(desc):
            s, e = m.span()
            if any(s < te and e > ts for ts, te in taken):
                continue
            if plain and capitalised_neighbour(desc, s, e):
                continue
            found.append((s, e, target))
            taken.append((s, e))
            linked.add(target)
            break
    for s, e, target in sorted(found, reverse=True):
        desc = desc[:s] + "[" + desc[s:e] + "](#" + target + ")" + desc[e:]
    return desc


def dedupe(entries):
    """Drop exact repeats of an entry (ignoring links and anchors); stop on real clashes."""
    seen, kept, problems = {}, [], []
    for term, desc, line in entries:
        key = slug(term)
        text = (term, OUR_LINK.sub(r"\1", desc).strip())
        if key not in seen:
            seen[key] = (text, line)
            kept.append((term, desc))
        elif seen[key][0] == text:
            print(f"Removed duplicate of '{term}' on line {line} (same as line {seen[key][1]}).")
        else:
            problems.append(f"  '{term}' on line {line} and '{seen[key][0][0]}' on line {seen[key][1]}")
    if problems:
        sys.exit("These entries share a name but have different text. Keep one of each pair "
                 "(or rename one), then run again:\n" + "\n".join(problems))
    return kept


def sort_key(term):
    return re.sub(r"[^a-z0-9 ]", "", term.lower())


def last_updated(path, previous):
    """Date of the last commit that changed the file; else the date already in it; else today."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path],
                             capture_output=True, text=True, check=True).stdout.strip()
        if out:
            d = datetime.date.fromisoformat(out)
            return f"{d.day} {d:%B %Y}"
    except (OSError, subprocess.CalledProcessError, ValueError):
        pass
    if previous:
        return previous
    d = datetime.date.today()
    return f"{d.day} {d:%B %Y}"


def issue_url(previous):
    """New-issue link for this repo. GitHub Actions supplies the repo name; otherwise keep the old link."""
    repo = os.environ.get("GITHUB_REPOSITORY")
    if repo:
        server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
        return f"{server}/{repo}/issues/new?template={ISSUE_TEMPLATE}"
    return previous


def build(text, path="glossary.md"):
    lines = text.splitlines()
    preamble, entries, in_body = [], [], False
    old_date = old_url = None
    for i, line in enumerate(lines):
        meta = META.match(line)
        if meta:
            old_date, old_url = meta.group("date").strip(), meta.group("url")
            continue
        if line.strip() == BACK_TO_TOP:
            continue
        m = ENTRY.match(line)
        if m:
            in_body = True
            entries.append((m.group("term"), m.group("desc"), i + 1))
        elif not in_body and not line.startswith("### ") and not LETTER_BAR.match(line):
            preamble.append(line)
        elif line.strip() == "" or line.startswith("### ") or LETTER_BAR.match(line):
            in_body = True
        else:
            sys.exit(f"Line {i + 1} is not an entry, a heading or blank, so the script won't touch the file:\n  {line}")
    if not entries:
        sys.exit("No entries found.")
    entries = dedupe(entries)

    pats = build_patterns(entries)
    groups = {}
    for term, desc in sorted(entries, key=lambda e: sort_key(e[0])):
        letter = sort_key(term)[0].upper()
        groups.setdefault(letter, []).append(
            f'- <a name="{slug(term)}"></a>**{term}**: {link_description(desc, slug(term), pats)}'
        )
    bar = '<a name="top"></a>' + " · ".join(
        f"[{c}](#{c.lower()})" if c in groups else c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    meta = f"_Last updated: {last_updated(path, old_date)}"
    url = issue_url(old_url)
    meta += f" · [Suggest a change]({url})_" if url else "_"
    while preamble and preamble[-1].strip() == "":
        preamble.pop()
    out = preamble + ["", meta, "", bar]
    for letter in sorted(groups):
        out += ["", f'### <a name="{letter.lower()}"></a>{letter}', ""] + groups[letter] + ["", BACK_TO_TOP]
    return "\n".join(out) + "\n"


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    path, check = args[0], "--check" in args
    with open(path, encoding="utf-8") as f:
        old = f.read()
    new = build(old, path)
    if check:
        if new != old:
            print(f"{path} needs updating: run python scripts/link_terms.py {path}")
            sys.exit(1)
        print(f"{path} is up to date.")
        return
    if new != old:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"Updated {path}.")
    else:
        print(f"{path} already up to date.")


if __name__ == "__main__":
    main()
