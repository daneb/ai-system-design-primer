# Plan

This file is the record of how the primer was built, the definition of done for a section, and the
live list of claims not yet verified. The forward plan is [ROADMAP.md](ROADMAP.md); live progress is
in the [README](README.md#progress) (`python3 scripts/primer.py status`).

Basis: [research/AI system design primer feasibility.md](research/AI%20system%20design%20primer%20feasibility.md)
(1 Nov 2026). Its verdict: feasible, with a stable core of roughly 25–35 converged patterns and a smaller
frontier that must be dated and rewritten on a schedule. The hard part is staying current, not writing.

## Status: first release (2 November 2026)

- **44 sections**, all reviewed by the author and published. 21 claims remain open (below); no
  section has more than two. 3.8, 3.10, 3.15, 3.17, 3.18, 5.2 and 5.4 moved from review to published
  on 3 November 2026.
- **26 deep dives, 31 labs (17 with charts), 54 diagrams, 8 ADRs**, and a flashcard deck exported as
  TSV and as an Anki package.
- **CI** checks front matter, review dates, the README, diagrams, links, flashcards and every lab.
- **Since the first release (2026-12-05):** 3.19 Agent harness and 4.9 Design a software factory added as drafts,
  with Lab 4.9; 3.9 extended with agent definitions and the agency spectrum. 5.7 Pattern catalogue added as a
  draft (2026-12-06), with the research behind it in `research/`; then 3.20 Retrieval over graphs and
  structured data and 4.10 Design a text-to-SQL analytics assistant (drafts, with Labs 3.20 and 4.10), newer
  retrieval and agent patterns in the 3.4, 3.6, 2.3, 3.9 and 3.10 deep dives, and reproducible labs (pinned
  dependencies, machine-independent charts). 32 claims open at that point. 3.21 Agent identity and
  authorisation (draft, with Lab 3.21) and MCP against its alternatives in 3.10 added 2026-12-29. 34 claims now open.

## Definition of done for a section

1. **Read** at least two primary sources from different providers or independent research (paper,
   specification, provider documentation, engineering post). Note anything that conflicts.
2. **Write the deep dive first**, then the primer page as its summary, from the templates: key terms,
   how it works, a worked example, when to use and avoid, disadvantages, risk and controls, cloud
   mapping, sources ([ADR 0007](adr/0007-primer-and-deep-dive.md)).
3. **Draw** the diagram as a Mermaid source in `images/src/` and render it to SVG with alt text
   ([STYLE.md, Diagrams](STYLE.md#diagrams)).
4. **Prove one claim** where practical: a lab in `labs/<section-id>/` with the prediction written
   before the run, and a chart if it sweeps a number.
5. **Write 3–6 flashcards.**
6. **Verify** every number and link. Add anything not confirmed against a primary source to the table
   below, and mark it "not verified" where it appears in a page's tables. Set `last_verified`, `review_by` and
   `owner`, then run `primer.py check`, `readme`, `flashcards` and `labs`, and `diagrams.py check`.
7. **Status:** `draft` while writing; `review` once the author has reviewed it; `published` once two
   or fewer open verification items name it.

## How the first release was built

Built 1–2 November 2026, in the phase order of the original plan: the stable core first, the frontier
last. Each section followed the definition of done above.

- [x] Feasibility research; repository layout; section, deep-dive and solved-design templates
- [x] `scripts/primer.py` (check, status, readme, flashcards, anki, labs) and `scripts/diagrams.py`
- [x] CI: front matter and review dates, README freshness, diagrams, flashcards, labs, link check
- [x] ADRs 0001–0008, STYLE.md, CONTRIBUTING.md, licences, Code of Conduct, security policy
- [x] Roadmap P0 and P1 work: key terms and examples, glossary, diagram style and SVG rendering, lab
  charts, step-by-step mechanisms, Part 0 foundations, verification of stable sections ([ROADMAP.md](ROADMAP.md))

### Phase 0: Scaffold, orientation, method and foundations

- [x] **0** Orientation — published
- [x] **0.1** Tokens, context and sampling — published (1 open item)
- [x] **0.2** Inside a model call: prefill, decode and reasoning — published (1 open item)
- [x] **0.3** Tool calling and structured output — published
- [x] **1** How to approach an AI system design question — published (1 open item)
- [x] **5.6** Glossary — published

### Phase 1: The stable spine

- [x] **2.1** Cost vs quality vs latency — published
- [x] **2.2** Determinism vs autonomy — published (1 open item)
- [x] **2.4** Capability vs security — published (1 open item)
- [x] **2.6** Prompting vs RAG vs fine-tuning — published (1 open item)
- [x] **3.1** AI gateway and router — published (2 open items)
- [x] **3.2** Input guardrails — published (1 open item)
- [x] **3.4** Retrieval pipeline — published
- [x] **3.6** Vector stores — published (1 open item)
- [x] **3.12** Output guardrails and validation — published (1 open item)
- [x] **3.15** Evals
- [x] **3.17** Security
- [x] **4.2** Design an enterprise RAG assistant — published

### Phase 2: Serving and economics

- [x] **2.7** Throughput vs per-request latency in serving — published (1 open item)
- [x] **3.7** Model layer: selection, structured outputs, streaming — published (1 open item)
- [x] **3.8** Serving internals
- [x] **3.13** Caching — published (1 open item)
- [x] **3.14** Asynchronism: batch, durable execution, back-pressure — published (1 open item)
- [x] **3.18** Model adaptation
- [x] **4.1** Design an LLM inference API — published (1 open item)
- [x] **4.3** Design an enterprise AI gateway — published
- [x] **4.7** Design an eval and release pipeline — published
- [x] **5.1** Numbers every AI engineer should know — published (2 open items)

### Phase 3: Agents and the frontier

- [x] **2.3** Context stuffing vs retrieval — published (1 open item)
- [x] **2.5** Single-agent vs multi-agent — published
- [x] **3.3** Context engineering — published (1 open item)
- [x] **3.5** Agentic retrieval and the long-context boundary — published (2 open items)
- [x] **3.9** Workflows and agents — published
- [x] **3.10** Multi-agent topologies and protocols (MCP, A2A)
- [x] **3.11** Agent memory — published (1 open item)
- [ ] **3.19** Agent harness — draft, added 2026-12-05 (2 open items)
- [ ] **3.20** Retrieval over graphs and structured data — draft, added 2026-12-06, with Lab 3.20 (4 open items)
- [ ] **3.21** Agent identity and authorisation — draft, added 2026-12-29, with Lab 3.21 (2 open items)
- [x] **3.16** Observability — published (1 open item)
- [x] **4.4** Design a regulated document-review assistant — published (1 open item)
- [x] **4.5** Design a customer-support agent — published (1 open item)
- [x] **4.6** Design a coding agent platform — published (1 open item)
- [ ] **4.9** Design a software factory — draft, added 2026-12-05, with Lab 4.9 (2 open items)
- [ ] **4.10** Design a text-to-SQL analytics assistant — draft, added 2026-12-06, with Lab 4.10 (2 open items)

### Phase 4: Cross-cutting appendices

- [x] **4.8** Additional design questions — published
- [x] **5.2** Cloud mapping: Azure, AWS, Google Cloud
- [x] **5.3** Pattern crosswalk — published (2 open items)
- [x] **5.4** Governance crosswalk: OWASP, FINOS, EU AI Act
- [x] **5.5** Real-world architectures and engineering blogs — published
- [ ] **5.7** Pattern catalogue — draft (2026-12-06), awaiting author review

## Verification debt

### What "confirmed" and "not verified" mean

A claim is **confirmed** when someone has read it in its primary source and it matches, on a recorded
date (the page's `last_verified`). The primary source is where the claim originates:

- **the provider's own documentation**, for prices, limits, defaults and features;
- **the paper itself**, for research results, not a blog post or abstract about it;
- **the standard or regulation**, for OWASP, FINOS, NIST and the EU AI Act;
- **our own arithmetic or lab**, for derived numbers. These are checked as calculations but are
  illustrative, not measurements of real systems, and the pages say so.

Confirmed means accurately sourced, not necessarily true: a vendor's benchmark can be quoted exactly
and still be a vendor's claim, and those are labelled "(vendor)". Confirmation is also a point in time;
providers change their documentation, which is why every section has a review date.

**Not verified** doesn't mean wrong. It means the claim hasn't met that standard yet. Every open claim
below has one of four kinds, which says what it takes to clear it:

| Kind | Meaning | To clear it | Open |
|---|---|---|---|
| Second-hand | Known only from a blog, summary, search snippet, aggregator or vendor claim | Find and read the primary source | 14 |
| Source not read | The primary source exists, but the relevant part hasn't been read in full | Read it | 9 |
| Not researched | Nobody has looked yet, often a cloud-mapping cell or a newer development | Research it | 8 |
| Needs an expert | A judgement, such as how a regulation applies, that a source can't settle | Ask a qualified reviewer, such as legal or compliance | 3 |

Sources read through automated tools can be misread; for legal, regulatory and high-stakes figures, a
person's own read of the source is the confirmation that counts.

### Open claims

Each row names the sections that use the claim. Where a claim appears in a page's table it is marked
"not verified". To clear one: read the primary source (or ask the expert), fix or confirm the page, set
its `last_verified`, delete the row, and add a changelog line in the
[glossary](docs/5-appendix/5.6-glossary.md#changelog). A section in review moves to published once two
or fewer rows name it.

| Claim | Kind | Problem | Needed by |
|---|---|---|---|
| Cache multipliers and TTLs per provider | Second-hand | Anthropic, OpenAI, Google, Azure and AWS Bedrock confirmed first-party (Nov 2026); per-model OpenAI read discounts and Anthropic automatic caching by default still via secondary sources | 3.13, 5.1 |
| Managed agent memory (Foundry, Memory Bank, AgentCore) | Source not read | Docs seen via search snippets, not read in full; Foundry throughput figure secondary; OpenAI long-term memory API absence unconfirmed | 3.3, 3.11 |
| AWS and OpenAI first-party long-context-vs-RAG guidance | Not researched | Not found | 2.3 |
| Coding-agent search choices (Codex, Cline, Cursor) and Claude Code "agentic search beat RAG" | Second-hand | Secondary sources and an interview; arXiv 2608.01507 seen via abstract only | 3.5 |
| Bedrock agentic retrieval and Vertex AI Search agentic features | Second-hand | AWS blog only; Google not checked | 3.5 |
| OTel GenAI conventions details (repo move, versions, operations); Google Cloud Trace for ADK; Anthropic telemetry | Second-hand | Secondary sources; Google and Anthropic not checked first-party | 3.16 |
| τ-bench policy-removal effect (−22.4% airline) | Source not read | Not found in the paper's HTML text (likely in a figure or appendix); Klarna, Stanford and the τ-bench pass^k figures confirmed 2026-11-02 | 4.5 |
| EU AI Act: contract review not high-risk | Needs an expert | Primer's reading of Annex III; confirm with legal | 4.4 |
| Coding-agent sandbox details (Codex two-phase, Copilot firewall and approvals) | Source not read | First-party docs seen via search; GitHub concept page redirected | 4.6 |
| Tokens per word, embedding dimensions, KV-cache bytes, GPU memory and bandwidth | Not researched | Tokens per word confirmed (OpenAI); KV-cache formula derived; GPU memory and bandwidth confirmed on NVIDIA's pages (2026-11-02); embedding dimensions not covered | 5.1 |
| Huyen's platform build-up order | Source not read | Secondary synthesis; check *AI Engineering* ch. 10 | 1, 3.1 |
| Lakshmanan & Hapke pattern names | Source not read | Possibly a revised edition; not mapped in 5.3 | 5.3 |
| Gulli chapter titles and Fowler pattern names in 5.3 | Source not read | From memory of the published contents; check against the book and article | 5.3 |
| EU AI Act article mapping per risk in 5.4 | Needs an expert | Primer's reading; confirm with legal | 5.4 |
| Prompt Shields input limits (2024 figures); Azure PII masking and custom categories; open-source guardrails (Llama Guard, Prompt Guard, NeMo, Presidio) | Not researched | Possibly outdated / not researched | 3.2, 5.2 |
| Tool-call authorisation, sandboxes and red-teaming services for Azure, Google, OpenAI | Not researched | Not researched | 3.17, 5.2 |
| Newer models' pass^k on τ-bench | Not researched | Paper figures confirmed (GPT-4o retail ≈61% pass^1, ≈25% pass^8); current leaderboards not checked | 2.2, 3.15 |
| Anthropic 529 overload semantics; OpenAI, Google, Azure, AWS batch limits | Second-hand | Secondary sources | 3.14 |
| OpenAI snapshot pinning guidance; Anthropic dateless IDs are pinned | Second-hand | Secondary sources quoting provider docs | 3.7 |
| EU AI Act Art. 15 (accuracy for high-risk systems) | Source not read | 3.15 now states Art. 15(1) and (3) as given by the AI Act Explorer's copy of the text; EUR-Lex's page didn't load in full. A person's read of Art. 15 on EUR-Lex clears it | 3.15, 5.4 |
| "Change temperature or top-p, not both" and reasoning models rejecting sampling settings | Second-hand | Azure confirmed first-party; Anthropic and OpenAI via secondary sources (Anthropic API reference didn't load in full, 2026-11-02) | 0.1, 0.2 |
| HAL per-scaffold cost and accuracy figures (e.g. two web scaffolds about two points apart, about 9× apart in cost) | Source not read | Abstract and introduction read; per-scaffold tables read only via a summary | 3.19 |
| Agent-harness release status (Microsoft Agent Framework harness experimental features; AWS AgentCore harness GA date) and Google's absence of a "harness" term | Not researched | Pages read 2026-12-05; status changes fast; Google checked by search only | 3.19 |
| DORA 2025: share of respondents using AI (~90%), sample (~5,000), throughput up and instability still up | Second-hand | Amplifier thesis read on dora.dev; figures from Google's announcement and press via search; full report not read | 4.9 |
| Published software factories (StrongDM rules and scenarios; OpenAI ~1M lines, ~1,500 PRs) | Second-hand | Read first-party, but they are vendor self-reports with no outcome data; no independent replication exists | 4.9 |
| Whether automated holdout validation satisfies independent-review controls (SOX change management, PCI DSS secure development) | Needs an expert | Primer's reading; ask audit | 4.9 |
| Spider 2.0: best agent 21.3% of tasks, against 91.2% on Spider 1.0 and 73.0% on BIRD | Second-hand | From the ICLR 2025 abstract via search; read the paper's results table. (Han et al.'s GraphRAG figures used in 3.20 were read in the paper's own tables; its cost table and GraphRAG-Bench results were not used.) | 3.20, 4.10, 5.7 |
| AWS Bedrock Knowledge Bases: GraphRAG preview Dec 2024 and GA March 2025; structured data retrieval Dec 2024 | Second-hand | Dates from AWS What's New pages via search; the GA blog post didn't load. User-guide limits were read in full | 3.20 |
| Release status of Fabric data agent NL2SQL (GA), AlloyDB AI natural language (preview) and the Conversational Analytics API | Second-hand | From search results over first-party docs; product names and status change fast | 3.20, 4.10 |
| HippoRAG: up to 20% better multi-hop retrieval; one step 10–30× cheaper and 6–13× faster than iterative retrieval | Second-hand | From the abstract via search (an earlier version said 10–20×); read the paper | 3.20 |
| OpenAI has no agent identity product; Azure API Management policies on tool arguments | Not researched | Only OpenAI's MCP guide was read; the API Management policy reference was not checked | 3.21 |
| Release status of agent identity services (Entra Agent ID, AgentCore Identity, Google Agent Identity) and of the ID-JAG, transaction-token and workload-grant drafts | Not researched | Pages read 2026-12-29, but general-availability status was not established for each feature; drafts change often | 3.21 |
| CodeAct "up to 20% more tasks across 17 models" and venue; Anthropic's code execution with MCP (loads tools on demand, filters in the sandbox) | Second-hand | CodeAct abstract via search; Anthropic post via search excerpts only. Its token-saving figures were deliberately not used | 3.9 |
| Multi-query with fusion ("RAG-Fusion"): recall gains, disputed answer gains | Source not read | The original write-up wasn't found; described from later papers via search | 3.4 |

## Research gaps

Topics the feasibility study didn't cover, and where they stand.

- **Covered:** gateway and router products and routing research (3.1; RouteLLM not yet read); GraphRAG
  (3.4); memory taxonomies (3.11); structured outputs (3.7, 3.12); MCP revisions (3.10, with open items
  above); Azure and Bedrock service mappings (5.2, with open items above).
- **Open:** Google's agent whitepapers (3.9); OpenAI's agent guide definition re-read from the PDF (3.9 deep dive; the PDF didn't extract on 2026-12-05).

## Decisions

| Decision | Outcome | Record |
|---|---|---|
| Licence | CC BY 4.0 for content, MIT for code | [ADR 0008](adr/0008-licences.md) |
| Visibility | Public, from the first release | 2 November 2026 |
| Hosting | github.com/daneb/ai-system-design-primer | — |
| Publishing sections as standalone articles | Open: decide where | — |
