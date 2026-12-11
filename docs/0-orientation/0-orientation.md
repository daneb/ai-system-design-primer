---
id: "0"
title: "Orientation"
phase: 0
maturity: stable
status: published
last_verified: 2026-11-02
review_by: 2027-11-01
owner: "@daneb"
---

# 0 Orientation

## What this is

A primer on designing systems built around large language models: gateways, retrieval, agents,
serving, evals, security and governance. It follows the arc of the
[System Design Primer](https://github.com/donnemartin/system-design-primer), which taught a generation
of engineers that every design decision is a trade-off:

| Part | What it gives you | Classic equivalent |
|---|---|---|
| 0.1–0.3 Foundations | How a model call works: tokens, context, prefill and decode, tool calling | None: the classic assumes you know how a web request works |
| 1 Method | A repeatable way to work through any AI design question | "How to approach a system design interview question" |
| 2 Trade-offs | The handful of tensions behind almost every decision | Performance vs scalability, latency vs throughput, CAP |
| 3 Components | Each building block, in the order a request meets it | DNS → CDN → load balancer → … → security |
| 4 Solved designs | Worked end-to-end designs on a shared template | Pastebin, Twitter timeline, web crawler |
| 5 Appendix | Reference numbers, cloud mappings, crosswalks, glossary | Latency numbers, real-world architectures |

## Key terms

- **Large language model (LLM):** a model trained on large amounts of text that writes text in response to a prompt.
- **Primer page and deep dive:** each topic has a short page to learn from and a longer reference page with provider details, numbers and controls.
- **Maturity tag:** how settled a section is: stable (`S`), mixed (`S/F`), frontier (`F`) or speculative (`?`).
- **last_verified / review_by:** when a section's sources were last checked, and when they must be checked again.
- **Lab:** a small runnable script that tests a claim from the section, with the prediction written down first.

More in the [glossary](../5-appendix/5.6-glossary.md).

## Who it is for

- **Interview candidates.** "GenAI system design" is now a recognised interview round at AI labs and
  AI-heavy companies, often with a separate evaluation round
  ([techinterview.org](https://www.techinterview.org/post/3233476396/what-genai-engineer-interviews-test/)).
  Parts 1, 2 and 4 are the core.
- **Engineers new to AI.** Start with the foundations, [0.1](0.1-tokens-context-and-sampling.md) to
  [0.3](0.3-tool-calling.md): they explain the terms every later page assumes.
- **Practising engineers** building on model APIs. Parts 2 and 3, then the solved design closest to
  your system.
- **Enterprise architects and review boards.** Every deep dive has a "Risk and controls" table that
  maps to OWASP, FINOS and EU AI Act references. Start with [3.17 Security](../3-components/3.17-security.md)
  and the [governance crosswalk](../5-appendix/5.4-governance-crosswalk.md).

## How to read a section

Every topic has the same shape. The primer page covers what it is, key terms, a worked example, when
to use it, when to avoid it, its disadvantages and flashcards. The deep dive holds the provider survey,
numbers, risk and controls, and cloud mapping. Most topics also have a lab: a small script that tests
one claim, with the prediction written down before the run.

Each section is also labelled with how settled its content is:

| Tag | Maturity | Meaning | Reviewed |
|---|---|---|---|
| `S` | stable | Independent sources agree on the concept and the names | Every 12 months |
| `S/F` | mixed | The concept is stable; the specifics (products, standards, numbers) are moving | Every 6 months |
| `F` | frontier | Still being worked out in public; expect rewrites | Every 3 months |
| `?` | speculative | Research-grade or contested | Every 3 months |

The `last_verified` date at the top of a section is the day its sources were last checked. The build
fails when a review is overdue, so a date in the past is a promise that someone looked.

AI moves fast, but less of it moves than it seems. The stable core is small. It's the five workflow
patterns and agent loop from Anthropic's
[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). It's also
the retrieval pipeline, gateways and caching, evals, guardrails and the prompt-injection threat model.
What churns is mostly products, protocols and multi-agent designs. Learn the core well and treat the
frontier as news.

## Example

An engineer has a week before a design interview at a company building AI products. They read the
foundations (0.1–0.3) and the method (Part 1), then trade-offs 2.1, 2.2 and 2.4, then the five
components marked in the study guide.
On day four they work the enterprise RAG assistant (4.2) on paper before reading the solution, and
compare their token estimate with the one in the page. Each evening they review that day's flashcards.
On day six they run Lab 2.4 and classify the tools in their own team's chatbot. That last step is the
one most likely to come up: "What could an injected instruction make your system do?"

## Study guide

The [study guide](../../README.md#study-guide) suggests what to read with a week, a month or three
months. The [flashcards](../../README.md#anki-flashcards) build into an Anki deck with one sub-deck
per part, tagged by maturity so you can suspend frontier cards when a section is rewritten.

## Flashcards

Q: Which parts of AI system design are stable, and which churn?
A: Stable: the workflow patterns and agent loop, the retrieval pipeline, gateways, caching, evals, guardrails and the prompt-injection threat model. Churning: products, protocols and multi-agent designs.

Q: Why does each section carry a maturity tag?
A: To tell you what to learn deeply and what to treat as news: stable (S) concepts change slowly, while frontier (F) pages are rewritten every few months.

Q: What does a section's last_verified date tell you as a reader?
A: The day its sources and numbers were last checked. CI fails once its review_by date passes, so the date is a promise someone looked.

## Sources and further reading

- [System Design Primer](https://github.com/donnemartin/system-design-primer): the model for this primer's
  structure.
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
  (Anthropic, Dec 2024): the clearest statement of the stable workflow patterns.
- [Emerging patterns in building GenAI products](https://www.martinfowler.com/articles/gen-ai-patterns/)
  (Thoughtworks / martinfowler.com, 2025): patterns framed by the limitation each one addresses.
- Chip Huyen, *AI Engineering* (O'Reilly, Dec 2024): the most complete single book on the field.
