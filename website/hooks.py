"""MkDocs hook that builds the site from the repository's Markdown, in place.

The repository root is the site root, so every relative link written for GitHub (`../../images/x.svg`,
`../deep-dives/3.13-caching.md`, `../../labs/3.13-caching/README.md`) resolves unchanged. The hook:

- adds README.md, docs/, labs/, images/, adr/ and the project pages to the build (docs_dir holds only
  the site's stylesheet, script and favicon);
- builds the navigation from front matter with scripts/primer.py, so a new section appears on its own;
- puts a maturity, status and last-verified line and a Primer / Deep dive / Lab switch under each H1;
- renders `## Flashcards` Q:/A: pairs as collapsible cards (the source format is unchanged);
- gives the primer template's sections coloured panels, keyed by heading text (Key terms, Example,
  When to use / When to avoid side by side, Disadvantages, Go deeper), and marks "Step N" headings;
- sets a tall opening diagram beside the opening text on wide screens;
- turns README into a landing page (hero, "Start here" cards, part cards) without the GitHub-only lines;
- adds hover definitions for every glossary acronym;
- gives assets/javascripts/progress.js each page's section id, and the home page the section list;
- shows each lab's script and small data files on its page, with the steps to run it;
- lets Markdown render inside README's <details> block;
- points links to repository files that are not pages (lab scripts, templates, LICENSE) at GitHub.

Nothing here edits a source file.
"""
import json
import logging
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import primer  # noqa: E402  (the primer's own front-matter parser and section order)

log = logging.getLogger("mkdocs.hooks.primer")

PART_TABS = {"0": "Orientation", "1": "Method", "2": "Trade-offs", "3": "Components",
             "4": "Solved designs", "5": "Appendix"}
PROJECT_PAGES = [("Contributing", "CONTRIBUTING.md"), ("Style and method", "STYLE.md"),
                 ("Roadmap", "ROADMAP.md"), ("Plan and verification debt", "PLAN.md"),
                 ("Security", "SECURITY.md"), ("Code of conduct", "CODE_OF_CONDUCT.md")]
MATURITY = {
    "stable": ("S", "Stable core"),
    "mixed": ("S/F", "Stable concept, volatile specifics"),
    "frontier": ("F", "Frontier: expect rewrites"),
    "speculative": ("?", "Speculative"),
}
MEDIA = ("*.svg", "*.png", "*.jpg", "*.gif", "*.webp")

# Filled in on_files and read in on_page_markdown.
SITE = {"paths": set(), "views": {}, "blob": "", "repo": ""}


def rel(path):
    return path.relative_to(ROOT).as_posix()


def lab_dirs():
    """{section id: lab folder} for every lab with a README."""
    return {d.name.split("-", 1)[0]: d for d in sorted((ROOT / "labs").iterdir())
            if d.is_dir() and (d / "README.md").exists()}


def site_sources():
    pages = ["README.md"] + [p for _, p in PROJECT_PAGES]
    pages += [rel(p) for p in sorted((ROOT / "docs").rglob("*.md"))]
    pages += [rel(p) for p in sorted((ROOT / "adr").glob("*.md"))]
    pages += ["labs/README.md"] + [rel(d / "README.md") for d in lab_dirs().values()]
    media = []
    for folder in [ROOT / "images", ROOT / "images" / "anim", *lab_dirs().values()]:
        for pattern in MEDIA:
            media += [rel(p) for p in sorted(folder.glob(pattern))]
    return [p for p in pages if (ROOT / p).exists()] + media


def first_heading(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def short_title(title):
    """A nav label: the title before any subtitle, without "Design a" or a deep-dive suffix.
    "3.14 Asynchronism: batch, durable execution, back-pressure" becomes "Asynchronism"."""
    title = re.sub(r":\s*deep dive$", "", title)
    title = re.split(r":\s| \(", title)[0]
    title = re.sub(r"^Design an? ", "", title).strip()
    return title[:1].upper() + title[1:]


def nav_label(sid, title):
    return f"{sid} {short_title(title)}".strip()


def build_nav():
    sections = primer.load_sections()
    titles = {s["meta"].get("id"): s["meta"].get("title", "") for s in sections}
    deep = {d["meta"].get("id"): d for d in primer.load_deep_dives()}
    nav = [{"Home": "README.md"}]
    for part, tab in PART_TABS.items():
        group = [s for s in sections if s["meta"].get("id", "").split(".")[0] == part]
        if not group:
            continue
        items = [{nav_label(s["meta"]["id"], s["meta"].get("title", "")): rel(s["path"])} for s in group]
        dives = [deep[s["meta"]["id"]] for s in group if s["meta"]["id"] in deep]
        if dives:
            items.append({"Deep dives": [
                {nav_label(d["meta"]["id"], d["meta"].get("title", "")): rel(d["path"])} for d in dives]})
        nav.append({tab: items})
    labs = sorted(lab_dirs().items(), key=lambda kv: primer.id_key(kv[0]))
    nav.append({"Labs": [{"How the labs work": "labs/README.md"}] + [
        {nav_label(sid, titles.get(sid) or first_heading(d / "README.md")): rel(d / "README.md")}
        for sid, d in labs]})
    adrs = [{first_heading(p).replace("ADR ", "", 1): rel(p)} for p in sorted((ROOT / "adr").glob("*.md"))]
    nav.append({"About": [{t: p} for t, p in PROJECT_PAGES if (ROOT / p).exists()]
                + ([{"Decision records": adrs}] if adrs else [])})
    return nav


def on_files(files, config):
    for path in site_sources():
        files.append(File(path, str(ROOT), config["site_dir"], config["use_directory_urls"]))
    config["nav"] = build_nav()
    SITE["paths"] = {f.src_uri for f in files}
    SITE["repo"] = config["repo_url"].rstrip("/")
    SITE["blob"] = config["repo_url"].rstrip("/") + "/{kind}/" + config["edit_uri"].split("/")[1] + "/"
    views = {}
    for s in primer.load_sections():
        views.setdefault(s["meta"].get("id"), {})["Primer"] = rel(s["path"])
    for d in primer.load_deep_dives():
        views.setdefault(d["meta"].get("id"), {})["Deep dive"] = rel(d["path"])
    for sid, d in lab_dirs().items():
        views.setdefault(sid, {})["Lab"] = rel(d / "README.md")
    SITE["views"] = views
    SITE["abbr"] = glossary_abbreviations()
    return files


def glossary_abbreviations():
    """Markdown abbreviation lines (`*[TTFT]: ...`) for every glossary term written as
    "ACRONYM (expansion)", so hovering an acronym anywhere on the site shows its meaning."""
    out = []
    for line in primer.GLOSSARY.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| ([A-Z][A-Za-z0-9/&-]*)(?: \(([^)]+)\))? \| ([^|]+?) \|", line)
        if not m or len(re.findall(r"[A-Z]", m.group(1))) < 2:
            continue
        meaning = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", m.group(3)).replace("`", "")
        if len(meaning) > 220:
            meaning = meaning[:217].rsplit(" ", 1)[0] + "…"
        out.append(f"*[{m.group(1)}]: " + (f"{m.group(2)}. " if m.group(2) else "") + meaning)
    return "\n".join(out)


# --- page rewriting --------------------------------------------------------------------------------

CODE = re.compile(r"(^```.*?^```[ \t]*$|`[^`\n]+`)", re.S | re.M)
MD_LINK = re.compile(r"(\]\()([^)\s]+)")
REF_LINK = re.compile(r"^(\[[^\]]+\]:[ \t]*)(\S+)", re.M)
HTML_ATTR = re.compile(r"""(\b(?:src|href|srcset)=")([^"]+)(")""")


def outside_code(markdown, func):
    parts = CODE.split(markdown)
    return "".join(p if i % 2 else func(p) for i, p in enumerate(parts))


def resolve(page_uri, target):
    path, _, anchor = target.partition("#")
    if not path or re.match(r"^[a-z][a-z0-9+.-]*:", path) or path.startswith("/"):
        return None, None, anchor
    return posixpath.normpath(posixpath.join(posixpath.dirname(page_uri), unquote(path))), path, anchor


def github_url(resolved, anchor):
    kind = "tree" if (ROOT / resolved).is_dir() else "blob"
    return SITE["blob"].format(kind=kind) + quote(resolved) + (f"#{anchor}" if anchor else "")


def fix_link(page_uri, target, html=False):
    resolved, path, anchor = resolve(page_uri, target)
    if resolved is None or resolved.startswith(".."):
        return target
    if resolved in SITE["paths"]:
        if html and path.endswith(".md"):     # raw HTML is not rewritten by MkDocs
            stem = "index" if posixpath.basename(path) == "README.md" else posixpath.basename(path)[:-3]
            return posixpath.join(posixpath.dirname(path), stem + ".html") + (f"#{anchor}" if anchor else "")
        return target
    if (ROOT / resolved).exists():
        return github_url(resolved, anchor)
    if html:
        log.warning("Doc file '%s' has a raw HTML link to '%s', which is not found", page_uri, target)
    return target


def rewrite_links(markdown, page_uri):
    def text(chunk):
        chunk = MD_LINK.sub(lambda m: m.group(1) + fix_link(page_uri, m.group(2)), chunk)
        chunk = REF_LINK.sub(lambda m: m.group(1) + fix_link(page_uri, m.group(2)), chunk)
        chunk = HTML_ATTR.sub(lambda m: m.group(1) + fix_link(page_uri, m.group(2), html=True) + m.group(3), chunk)
        return re.sub(r"<details>", '<details markdown="1">', chunk)
    return outside_code(markdown, text)


def fmt_date(value):
    try:
        return f"{value.day} {value:%b %Y}"
    except (AttributeError, ValueError):
        return str(value) if value else ""


def page_head(page):
    uri = page.file.src_uri
    meta = page.meta or {}
    if uri.startswith("labs/") and uri.count("/") == 2:
        sid, current = posixpath.basename(posixpath.dirname(uri)).split("-", 1)[0], "Lab"
    elif uri.startswith("docs/") and meta.get("id"):
        sid = str(meta["id"])
        current = "Deep dive" if uri.startswith("docs/deep-dives/") else "Primer"
    else:
        return ""
    out = []
    views = SITE["views"].get(sid, {})
    if len(views) > 1:
        here = posixpath.dirname(uri)
        tabs = []
        for name in ("Primer", "Deep dive", "Lab"):
            if name not in views:
                continue
            if name == current:
                tabs.append(f'<span class="asdp-view is-active" aria-current="page">{name}</span>')
            else:
                href = posixpath.relpath(views[name], here)
                tabs.append(f"[{name}]({href}){{.asdp-view}}")
        out.append('<nav class="asdp-views" aria-label="Views of this topic" markdown="span">'
                   + " ".join(tabs) + "</nav>")
    bits = []
    if meta.get("maturity") in MATURITY:
        short, long = MATURITY[meta["maturity"]]
        bits.append(f'<span class="asdp-badge asdp-badge--{meta["maturity"]}" title="Maturity: {long}">'
                    f"{short}<span class=\"asdp-badge__label\"> · {long}</span></span>")
    if meta.get("status") in ("draft", "review", "planned"):
        bits.append(f'<span class="asdp-badge asdp-badge--status">{meta["status"].capitalize()}</span>')
    if meta.get("last_verified"):
        line = f"Last verified {fmt_date(meta['last_verified'])}"
        if meta.get("review_by"):
            line += f" · review by {fmt_date(meta['review_by'])}"
        bits.append(f'<span class="asdp-meta__date">{line}</span>')
    if bits:
        out.append('<div class="asdp-meta">' + "".join(bits) + "</div>")
    return '<div class="asdp-pagehead" markdown="1">\n' + "\n".join(out) + "\n</div>\n" if out else ""


def flashcards(markdown):
    block = re.search(r"^## Flashcards[ \t]*\n(.*?)(?=^## |\Z)", markdown, re.S | re.M)
    if not block:
        return markdown
    pairs = re.findall(r"^Q:\s*(.+?)\s*\nA:\s*(.+?)(?=\n\s*\n|\nQ:|\Z)", block.group(1), re.S | re.M)
    if not pairs:
        return markdown
    flat = lambda t: " ".join(t.split())
    cards = "\n".join(
        f'<details class="asdp-card" markdown="1">\n<summary markdown="span">{flat(q)}</summary>\n\n'
        f"{flat(a)}\n\n</details>" for q, a in pairs)
    intro = (f'<p class="asdp-cards__intro">{len(pairs)} cards. Answer each question in your head, '
             "then open it to check.</p>")
    body = f'{intro}\n\n<div class="asdp-cards" markdown="1">\n{cards}\n</div>\n\n'
    return markdown[:block.start(1)] + "\n" + body + markdown[block.end(1):]


FENCE = re.compile(r"^```.*?^```[ \t]*$", re.S | re.M)


def split_h2(markdown):
    """Split into [preamble, '## ...' section, ...], ignoring '## ' inside code fences."""
    fences = []
    masked = FENCE.sub(lambda m: fences.append(m.group(0)) or f"\x00{len(fences) - 1}\x00", markdown)
    unmask = lambda t: re.sub(r"\x00(\d+)\x00", lambda m: fences[int(m.group(1))], t)
    return [unmask(p) for p in re.split(r"(?m)^(?=## )", masked)]


# Primer-template sections that get a coloured panel (colours from STYLE.md § Diagrams).
SECTION_KINDS = [(r"Key terms$", "terms"), (r"Example$", "example"), (r"When to use$", "use"),
                 (r"When to avoid", "avoid"), (r"Disadvantages", "cons"), (r"Go deeper$", "deeper")]


def section_kind(section):
    heading = section.split("\n", 1)[0][3:].strip()
    return next((kind for pattern, kind in SECTION_KINDS if re.match(pattern, heading)), None)


def panel(section, kind):
    return f'<div class="asdp-sec asdp-sec--{kind}" markdown="1">\n\n{section.strip()}\n\n</div>\n\n'


def style_sections(markdown):
    parts = split_h2(markdown)
    out, i = [parts[0]], 1
    while i < len(parts):
        kind = section_kind(parts[i])
        nxt = section_kind(parts[i + 1]) if i + 1 < len(parts) else None
        if kind == "use" and nxt == "avoid":       # compare side by side on wide screens
            out.append('<div class="asdp-pair" markdown="1">\n\n' + panel(parts[i], kind)
                       + panel(parts[i + 1], nxt) + "</div>\n\n")
            i += 2
            continue
        out.append(panel(parts[i], kind) if kind else parts[i])
        i += 1
    markdown = "".join(out)
    # Solved designs: "## Step 3: High-level design" gets a step marker; the anchor is unchanged.
    return re.sub(r"(?m)^## Step (\d+): ", r'## <span class="asdp-step">Step \1</span> ', markdown)


DIAGRAM = re.compile(r"(<picture>.*?</picture>|^!\[[^\]]*\]\([^)\s]+\.svg\)[ \t]*$)"
                     r"((?:\s*^<!--.*?-->[ \t]*$|\s*^\*[^*\n][^\n]*\*[ \t]*$)*)", re.S | re.M)


def svg_ratio(page_uri, block):
    srcs = re.findall(r'(?:srcset|src)="([^"]+\.svg)"|\]\(([^)\s]+\.svg)\)', block)
    for a, b in srcs:
        path = ROOT / posixpath.normpath(posixpath.join(posixpath.dirname(page_uri), a or b))
        head = path.read_text(encoding="utf-8")[:600] if path.exists() else ""
        w, h = re.search(r'width="([\d.]+)', head), re.search(r'height="([\d.]+)', head)
        if w and h:
            return float(h.group(1)) / float(w.group(1))
    return 0


def lead_figure(markdown, page_uri):
    """A tall diagram above the opening text sits beside it on wide screens instead, so a reader
    sees words on the first screen. Wide diagrams stay where they are."""
    parts = split_h2(markdown)
    pre = parts[0]
    h1 = re.search(r"^# .*$", pre, re.M)
    if not h1:
        return markdown
    body = pre[h1.end():]
    m = DIAGRAM.search(body)
    if not m or svg_ratio(page_uri, m.group(1)) < 1.25:
        return markdown
    text = (body[:m.start()] + body[m.end():]).strip()
    if not text:
        return markdown
    lead = ('<div class="asdp-lead" markdown="1">\n<div class="asdp-lead__text" markdown="1">\n\n'
            f"{text}\n\n</div>\n"
            '<div class="asdp-lead__fig" markdown="1">\n\n'
            f"{m.group(0).strip()}\n\n</div>\n</div>\n\n")
    return pre[:h1.end()] + "\n\n" + lead + "".join(parts[1:])


# --- labs: the code on the page ---------------------------------------------------------------------

LAB_LANGUAGES = {".py": "python", ".json": "json", ".txt": "text"}
LAB_SHOWN_BYTES = 12_000          # a longer data file is linked, not shown


def lab_file(path):
    """One lab file as a closed panel, or as a link when it's too long to read on a page."""
    url, text = github_url(rel(path), ""), path.read_text(encoding="utf-8").rstrip()
    if path.suffix != ".py" and len(text) > LAB_SHOWN_BYTES:
        return f"[`{path.name}`]({url}) is {len(text) // 1000:,} KB of input data; read it on GitHub."
    lines = len(text.splitlines())
    fence = "`````"
    # Left out of search: a query should find the explanation, not a variable name.
    return (f'<details class="asdp-code" data-search-exclude markdown="1">\n'
            f'<summary markdown="span">`{path.name}` <span class="asdp-code__lines">{lines} lines</span></summary>\n\n'
            f"{fence}{LAB_LANGUAGES[path.suffix]}\n{text}\n{fence}\n\n[View on GitHub]({url})\n\n</details>")


def lab_code(markdown, uri):
    """Add a "Run it yourself" section (steps, script, data files) before a lab's exercises, read from
    the lab's folder at build time so the page can't drift from the script."""
    folder = (ROOT / uri).parent
    scripts = sorted(folder.glob("*.py"))
    if not scripts:
        return markdown
    data = [p for p in sorted(folder.iterdir()) if p.suffix in LAB_LANGUAGES and p.suffix != ".py"]
    source = "\n".join(p.read_text(encoding="utf-8") for p in scripts)
    numpy = re.search(r"^\s*(?:import|from) numpy", source, re.M)
    steps = [f"git clone {SITE['repo']}.git", f"cd {SITE['repo'].rsplit('/', 1)[1]}"]
    if numpy:
        steps += ["python3 -m venv .venv", ".venv/bin/pip install -r labs/requirements.txt"]
    steps += [f"{'.venv/bin/python' if numpy else 'python3'} {rel(p)}" for p in scripts]
    guide = posixpath.relpath("labs/README.md", posixpath.dirname(uri))
    needs = ("This lab needs numpy, so the steps install the pinned versions first (Python 3.12 or newer)." if numpy
             else "This lab needs only Python's standard library, so there is nothing to install.")
    section = (f"## Run it yourself\n\n{needs} No API key and no model calls.\n\n"
               "```sh\n" + "\n".join(steps) + "\n```\n\n"
               f"Then change an assumption in the script and run it again. "
               f"[How the labs work]({guide}) covers Windows and the rules every lab follows.\n\n"
               + "\n\n".join(lab_file(p) for p in scripts + data) + "\n\n")
    parts = split_h2(markdown)
    at = next((i for i, p in enumerate(parts) if p.startswith("## Exercises")), len(parts))
    parts[at - 1] = parts[at - 1].rstrip() + "\n\n"
    parts.insert(at, section)
    # The command near the top of the page assumes you have the script: point to it.
    parts[0] = re.sub(r"(?sm)(^```sh\n.*?^```[ \t]*$)",
                      lambda m: m.group(1) + "\n\n[See the code and how to run it](#run-it-yourself)",
                      parts[0], count=1)
    return "".join(parts)


# --- home page ----------------------------------------------------------------------------------

def landing(markdown):
    """README as a landing page: a hero, the "Start here" table as cards, the index as part cards.
    Every word comes from README.md or front matter; GitHub-only lines (badges, the link to this
    site) are left out."""
    parts = split_h2(markdown)
    pre, sections = parts[0], parts[1:]
    picture = re.search(r"<picture>.*?</picture>", pre, re.S)
    intro = [p.strip() for p in re.split(r"\n\s*\n", re.sub(r"<picture>.*?</picture>|<!--.*?-->", "", pre, flags=re.S))
             if p.strip() and not p.lstrip().startswith(("# ", "[![")) and "Read it as a website" not in p]
    sections_n = len(primer.load_sections())
    stats = (f"{sections_n} sections · {len(lab_dirs())} labs · {len(primer.collect_cards())} flashcards"
             f" · {len(primer.glossary_terms()[0])} glossary terms")
    hero = ('<div class="asdp-hero" markdown="1">\n\n# The AI System Design Primer\n\n'
            + "\n\n".join(intro)
            + "\n\n[Start with orientation](docs/0-orientation/0-orientation.md){ .md-button .md-button--primary }"
            " [Find a pattern by problem](docs/5-appendix/5.7-pattern-catalogue.md){ .md-button }\n\n"
            f'<p class="asdp-hero__stats">{stats}</p>\n\n</div>\n\n')
    out = [hero]
    for s in sections:
        heading = s.split("\n", 1)[0]
        if heading.startswith("## Start here"):
            rows = re.findall(r"^\| (?!If you are|---)(.+?) \| (.+?) \|[ \t]*$", s, re.M)
            cards = "\n".join(f'<div class="asdp-start" markdown="1">\n<p class="asdp-start__who">{who}</p>\n\n'
                              f"{what}\n\n</div>" for who, what in rows)
            out.append(f'{heading}\n\n<div class="asdp-starts" markdown="1">\n{cards}\n</div>\n\n')
            if picture:
                out.append(f'<div class="asdp-hero-figure" markdown="1">\n\n{picture.group(0)}\n\n</div>\n\n')
        elif heading.startswith("## Index of AI system design topics"):
            out.append(f"{heading}\n\n{part_cards()}\n\n")
        else:
            out.append(s)
    return "".join(out)


def part_cards():
    cards = []
    for part, name in primer.PARTS.items():
        group = [s for s in primer.load_sections() if s["meta"].get("id", "").split(".")[0] == part]
        if not group:
            continue
        items = []
        for s in group:
            m = s["meta"]
            maturity = m.get("maturity", "")
            label = MATURITY.get(maturity, ("", ""))[1]
            items.append(f'- [{nav_label(m["id"], m.get("title", ""))}]({rel(s["path"])})'
                         f' <span class="asdp-dot asdp-dot--{maturity}" title="{label}"></span>')
        wide = " asdp-part--wide" if len(group) > 10 else ""
        title, _, subtitle = name.partition(": ")
        cards.append(f'<div class="asdp-part{wide}" markdown="1">\n'
                     f'<p class="asdp-part__title"><span>{title}</span> {subtitle}'
                     f' <span class="asdp-part__count">{len(group)}</span></p>\n\n' + "\n".join(items) + "\n\n</div>")
    legend = ('<p class="asdp-legend"><span class="asdp-dot asdp-dot--stable"></span> stable core '
              '<span class="asdp-dot asdp-dot--mixed"></span> stable concept, volatile specifics '
              '<span class="asdp-dot asdp-dot--frontier"></span> frontier</p>')
    return legend + '\n\n<div class="asdp-parts" markdown="1">\n' + "\n".join(cards) + "\n</div>"


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    markdown = rewrite_links(markdown, uri)
    if uri == "README.md":
        page.meta["hide"] = ["navigation", "toc"]
        return landing(markdown) + "\n\n" + SITE["abbr"]
    markdown = flashcards(markdown)
    head = page_head(page)
    # Material reads `status` as its own page-status icon in the nav; ours is the review workflow.
    if "status" in page.meta:
        page.meta["primer_status"] = page.meta.pop("status")
    markdown = lead_figure(markdown, uri)
    if uri.startswith("labs/") and uri.count("/") == 2:
        markdown = lab_code(markdown, uri)
    if uri.startswith("docs/") and not uri.startswith("docs/deep-dives/"):
        markdown = style_sections(markdown)
    if head:
        m = re.search(r"^# .*$", markdown, re.M)
        at = m.end() if m else 0
        markdown = markdown[:at] + "\n\n" + head + "\n" + markdown[at:].lstrip("\n")
    if uri != rel(primer.GLOSSARY):
        markdown += "\n\n" + SITE["abbr"]
    return markdown


# --- reading progress (assets/javascripts/progress.js) --------------------------------------------

def html_uri(uri):
    """The built address of a page, from the site root (the home page)."""
    return uri[:-3] + ".html"


def progress_sections():
    """Every section in reading order, for the progress summary on the home page."""
    out = []
    for s in primer.load_sections():
        meta = s["meta"]
        dive = SITE["views"].get(meta["id"], {}).get("Deep dive")
        out.append({"id": meta["id"], "title": nav_label(meta["id"], meta.get("title", "")),
                    "href": html_uri(rel(s["path"])), "dive": html_uri(dive) if dive else None,
                    "verified": str(meta.get("last_verified", ""))})
    return out


def on_page_content(html, page, config, files):
    uri = page.file.src_uri
    if uri == "README.md":
        data = json.dumps(progress_sections(), ensure_ascii=False).replace("<", "\\u003c")
        return f'{html}\n<script type="application/json" id="asdp-sections">{data}</script>'
    if uri.startswith("docs/") and page.meta.get("id"):
        key = ("dd:" if uri.startswith("docs/deep-dives/") else "") + str(page.meta["id"])
        return (f'{html}\n<div class="asdp-progress" data-id="{key}"'
                f' data-verified="{page.meta.get("last_verified", "")}" hidden></div>')
    return html
