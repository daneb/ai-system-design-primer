# Contributing

By contributing you agree that your contribution is licensed under the repository's licences: CC BY 4.0
for content and MIT for code ([ADR 0008](adr/0008-licences.md)). Everyone taking part follows the
[Code of Conduct](CODE_OF_CONDUCT.md). Report security problems, or guidance that would make a system
less safe, privately as described in [SECURITY.md](SECURITY.md).

## Writing a section

Read [STYLE.md](STYLE.md) first: it sets the audience, voice, length budgets and research method.


1. Pick an item from [ROADMAP.md](ROADMAP.md), or a section from [PLAN.md](PLAN.md). Section stubs already exist under `docs/`.
2. Research into a deep dive first: copy [templates/deep-dive.md](templates/deep-dive.md) to
   `docs/deep-dives/<id>-<slug>.md`. Then write the primer page from
   [templates/section.md](templates/section.md) into the stub (or
   [templates/solved-design.md](templates/solved-design.md) for Part 4). Keep the stub's `id`, `title`,
   `phase` and `maturity`. See [ADR 0007](adr/0007-primer-and-deep-dive.md).
3. Set `status: draft`, `owner`, `last_verified` (the day you checked the sources) and `review_by`:
   - `stable`: within 12 months
   - `mixed`: within 6 months
   - `frontier` / `speculative`: within 3 months
4. Run the checks:
   ```sh
   python3 scripts/primer.py check
   python3 scripts/primer.py readme
   python3 scripts/primer.py flashcards
   ```
5. If the section has a lab, follow [labs/README.md](labs/README.md) and
   [templates/lab.md](templates/lab.md): prediction first, seeded, results pasted from the run.

## Previewing the website

The [website](https://daneb.github.io/ai-system-design-primer/) is built from the same Markdown with
MkDocs ([mkdocs.yml](mkdocs.yml), [website/](website/)); there is nothing extra to edit. To preview a
change:

```sh
python3 -m venv .venv && .venv/bin/pip install -r website/requirements.txt
.venv/bin/mkdocs serve           # http://127.0.0.1:8000/ai-system-design-primer/, reloads on save
.venv/bin/mkdocs build --strict  # writes build/site; fails on a broken link or anchor, as CI does
```

New sections, deep dives and labs appear in the site's navigation on their own, from front matter.
Links work as they do on GitHub; links to files that aren't pages (lab scripts, templates) point to
the repository. The coloured panels on primer pages key off the template's headings (Key terms,
Example, When to use, When to avoid, Disadvantages, Go deeper), so keep those names. Glossary
acronyms get hover definitions everywhere. `mkdocs serve` doesn't reload `website/hooks.py`;
restart it after changing that file.

Reading progress ([progress.js](website/assets/javascripts/progress.js)) is stored in the reader's
browser under section ids, so renaming a page keeps it but renumbering a section moves it to the
wrong page. Changing `last_verified` tells readers who finished the page earlier that it was
re-verified.

## Rules for content

- **Primary sources first.** Cite the paper, spec, or vendor engineering post, not a summary of it.
  If only a secondary source is available, say so in the citation.
- **Every number carries a source and an "as of" date.** Prefer ratios (cache read ≈ 0.1× input) to
  absolute prices. Derived arithmetic is labelled "derived" and shows its working.
- **No product names in primer prose.** Products go in the deep dive's Cloud mapping table and
  [5.2](docs/5-appendix/5.2-cloud-mapping.md).
- **Paraphrase.** Summarise sources in your own words; quote only short phrases where the exact wording
  matters.
- **Diagrams as text.** A Mermaid source in `images/src/`, rendered to SVG with `scripts/diagrams.py`;
  never a Mermaid block inside a page (see STYLE.md, Diagrams).
- **Flashcards.** 3–6 cards per primer page, in the form:
  ```
  Q: What three capabilities make up the lethal trifecta?
  A: Access to private data, exposure to untrusted content, and a way to communicate externally.
  ```
  A question and its answer are separated by a newline; cards are separated by a blank line.

## Reviewing an overdue section

When CI reports an overdue review, re-check each source and number, update or remove what has moved,
add a line to the changelog in [5.6](docs/5-appendix/5.6-glossary.md) if anything material changed,
and bump `last_verified` and `review_by`.
