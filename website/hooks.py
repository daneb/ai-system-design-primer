"""MkDocs hook that builds the site from the repository's Markdown, in place.

The repository root is the site root, so every relative link written for GitHub (`../../images/x.svg`,
`../deep-dives/3.13-caching.md`, `../../labs/3.13-caching/README.md`) resolves unchanged. The hook:

- adds README.md, docs/, labs/, images/, adr/ and the project pages to the build (docs_dir holds only
  the site's stylesheet, script and favicon);
- builds the navigation from front matter with scripts/primer.py, so a new section appears on its own;
- puts a maturity, status and last-verified line and a Primer / Deep dive / Lab switch under each H1;
- renders `## Flashcards` Q:/A: pairs as collapsible cards (the source format is unchanged);
- lets Markdown render inside README's <details> block;
- points links to repository files that are not pages (lab scripts, templates, LICENSE) at GitHub.

Nothing here edits a source file.
"""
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
SITE = {"paths": set(), "views": {}, "blob": ""}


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


def strip_suffix(title):
    return re.sub(r":\s*deep dive$", "", title)


def lab_title(folder):
    return re.sub(r"^Lab [\d.]+:\s*", "", first_heading(folder / "README.md"))


def build_nav():
    sections = primer.load_sections()
    deep = {d["meta"].get("id"): d for d in primer.load_deep_dives()}
    nav = [{"Home": "README.md"}]
    for part, tab in PART_TABS.items():
        group = [s for s in sections if s["meta"].get("id", "").split(".")[0] == part]
        if not group:
            continue
        items = [{f"{s['meta']['id']} {s['meta'].get('title', '')}".strip(): rel(s["path"])} for s in group]
        dives = [deep[s["meta"]["id"]] for s in group if s["meta"]["id"] in deep]
        if dives:
            items.append({"Deep dives": [
                {f"{d['meta']['id']} {strip_suffix(d['meta'].get('title', ''))}": rel(d["path"])} for d in dives]})
        nav.append({tab: items})
    labs = sorted(lab_dirs().items(), key=lambda kv: primer.id_key(kv[0]))
    nav.append({"Labs": [{"How the labs work": "labs/README.md"}] + [
        {f"{sid} {lab_title(d)}": rel(d / "README.md")}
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
    SITE["blob"] = config["repo_url"].rstrip("/") + "/{kind}/" + config["edit_uri"].split("/")[1] + "/"
    views = {}
    for s in primer.load_sections():
        views.setdefault(s["meta"].get("id"), {})["Primer"] = rel(s["path"])
    for d in primer.load_deep_dives():
        views.setdefault(d["meta"].get("id"), {})["Deep dive"] = rel(d["path"])
    for sid, d in lab_dirs().items():
        views.setdefault(sid, {})["Lab"] = rel(d / "README.md")
    SITE["views"] = views
    return files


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


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    if uri == "README.md":
        page.meta["hide"] = ["navigation"]
    markdown = rewrite_links(markdown, uri)
    markdown = flashcards(markdown)
    head = page_head(page)
    # Material reads `status` as its own page-status icon in the nav; ours is the review workflow.
    if "status" in page.meta:
        page.meta["primer_status"] = page.meta.pop("status")
    if head:
        m = re.search(r"^# .*$", markdown, re.M)
        at = m.end() if m else 0
        markdown = markdown[:at] + "\n\n" + head + "\n" + markdown[at:].lstrip("\n")
    return markdown
