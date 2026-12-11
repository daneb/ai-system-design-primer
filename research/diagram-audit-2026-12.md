# Diagram audit, December 2026

Every diagram in the primer was rendered, looked at as a reader would see it, and compared with the
page it illustrates: 59 Mermaid diagrams and 5 animations. The aim was to keep the look and the
intent of the originals and fix what a cold reader would trip on. Nothing was redrawn for taste.

## Method

Each diagram was rendered to an image with the same renderer and font as the committed SVGs. It was
then read beside its page and its `.mmd` source, and scored 1 to 5 on four criteria.

| Criterion | 5 means |
|---|---|
| **Accuracy** | Every arrow and box says what the page says; nothing implies a flow that doesn't happen; loops have exits |
| **Readability** | No awkward line breaks, overlapping labels or crossing clutter; within the 1,131 px width limit |
| **Consistency** | Same look as the rest; the colour classes in [STYLE.md](../STYLE.md#diagrams) used for their meaning; a concept drawn the same way in the primer and its deep dive |
| **Mechanism** | Shows how the thing works or what differs between options, not just a list of names ([the test](#the-test-for-a-diagram)) |

Scores are one reviewer's judgement against those definitions.

### The test for a diagram

A diagram earns its place when a reader sees a mechanism they would otherwise have to assemble from
prose: where data flows, what changes between two options, which step loops. Boxes with no arrows
between them are a list, and a list belongs in the text.

## What was found

**The renderer was not pinned, and the house look had already split.** `scripts/diagrams.py` ran
`npx @mermaid-js/mermaid-cli` with no version. Mermaid 12 changed the default look from "classic" to
"neo", which adds drop shadows, darker panel borders and different wrapping. The five newest diagrams
(3.19, 3.20, 4.9, 4.10 and 5.7, all from 5–6 December) had been rendered in neo, and the other 54 in
classic. The script now pins mermaid-cli 11.17.1, and all 59 are classic. STYLE.md also says to install
Inter before rendering: without it Mermaid measures a fallback font, and the boxes come out narrower
than the rest.

**Six diagrams said something the page doesn't.**

- **0.1:** the sampled token went back to the model. The page, and the animation this diagram stands in
  for, append it to the context window. A reduced-motion reader saw a different mechanism from everyone else.
- **3.8:** drawn as a one-pass pipeline. Decode's loop, one token per step with the batch re-formed
  every step, is the point of the page, and it wasn't there.
- **3.9:** the agent loop had no exit. The workflow panel was five unconnected names, so the diagram
  never showed the difference it is about: a fixed path against a chosen one.
- **4.5:** the output checks hung off to one side. No reply reached the customer, and the FAQ path
  skipped the checks.
- **4.9:** the risk-tier gate had no exits, and every change went through human review. The dark lane,
  which is the subject of the page, was invisible. The hidden scenarios didn't connect to anything.
- **3.13:** a response-cache hit ended at "Stored answer" and never reached the person who asked.

**Others were missing an exit the page relies on.** The 3.11 memory write had no "fails check"
branch, though that check is the page's control against memory poisoning. 3.18 had no "doesn't beat
the baseline" branch. 4.7 had no rollback from the canary, and 3.14 had no back-pressure, which is in
its title.

**Primer and deep dive disagreed on the same concept.** In 3.2, user input was `untrusted` on the
primer page and `human` in the deep dive. In 3.6 and the HNSW diagram, the query embedding was
`model` (indigo) in some diagrams and `data` (amber) in others. In 2.4, sensitive data was a cylinder
in one and a box in the other. They now match.

**Line breaks.** Mermaid wraps any line wider than about 200 px wherever it likes, which produced
breaks such as "queue-, cache- and prefix- / aware" and "what do I need to / know?". Labels now break
by hand, and STYLE.md says how.

## New rules in STYLE.md

Four rules were added under "Diagrams", so the next diagram matches these:

- **Label lines** under about 24 characters, broken by hand with `<br/>`.
- **Label an arrow** when the boxes don't already say what moves along it.
- **Draw every exit:** every outcome of a diamond, the end of every loop, and an answer that reaches the
  person who asked. A diamond with one way out is a box.
- **Same thing, same look** in every diagram, primer and deep dive alike.

## Scores

A / R / C / M = accuracy, readability, consistency, mechanism. "—" in What changed means the diagram
was reviewed and left alone.

| Diagram | Before A/R/C/M | After A/R/C/M | What changed |
|---|---|---|---|
| readme | 4/5/5/4 | 4/5/5/4 | — (static fallback of the README animation; retrieval drawn feeding the model, as in the animation) |
| 0.1 | 3/5/5/4 | 5/5/5/5 | Token appended to the context window, not the model; window holds the tokens; matches the animation |
| 0.2 | 5/5/5/4 | 5/5/5/5 | Cache arrows labelled `writes` and `read every step` |
| 0.3 | 5/5/5/5 | 5/5/5/5 | — |
| 1 | 5/5/4/5 | 5/5/4/5 | — (Harden is `control`, which fits) |
| 2.1 | 3/2/5/2 | 5/4/5/4 | Each side of the triangle now names the lever that trades that pair; was three boxes in a row |
| 2.2 | 5/5/4/4 | 5/5/4/4 | — |
| 2.3 | 5/5/4/5 | 5/5/4/5 | — |
| 2.4 | 5/5/5/5 | 5/5/5/5 | — |
| 2.5 | 5/5/5/4 | 5/5/5/5 | Lead-to-sub-agent arrows labelled `brief` |
| 2.6 | 5/5/5/5 | 5/5/5/5 | — |
| 2.7 | 4/5/5/2 | 5/5/5/4 | Arrows labelled `gain` and `cost`, so the trade-off is on the picture |
| 3.1 | 5/5/4/5 | 5/5/4/5 | Usage arrow labelled `records` |
| 3.2 | 5/4/4/5 | 5/5/5/5 | Hand-broken label; redacted input is `data` |
| 3.3 | 5/5/5/5 | 5/5/5/5 | — |
| 3.4 | 5/5/5/5 | 5/5/5/5 | — |
| 3.5 | 5/4/5/5 | 5/5/5/5 | Hand-broken label |
| 3.6 | 4/4/5/4 | 5/5/5/4 | The filter is a step (box), not a one-exit diamond |
| 3.7 | 5/3/5/5 | 5/5/5/5 | Hand-broken label |
| 3.8 | 2/5/5/2 | 5/5/5/5 | Decode loop, scheduler re-forming the batch each step, labelled cache arrows |
| 3.9 | 3/5/5/2 | 5/5/5/5 | Workflow panel shows a fixed path; agent loop gets its `yes` exit |
| 3.10 | 5/5/5/5 | 5/5/5/5 | — |
| 3.11 | 4/5/5/4 | 5/5/5/5 | `fails check` branch to discard |
| 3.12 | 5/5/5/5 | 5/5/5/5 | — |
| 3.13 | 3/5/5/4 | 5/5/5/5 | A response-cache hit reaches the answer |
| 3.14 | 4/5/5/4 | 5/5/5/5 | Back-pressure from the queue to the caller |
| 3.15 | 5/4/5/5 | 5/5/5/5 | Hand-broken label |
| 3.16 | 5/5/5/5 | 5/5/5/5 | — |
| 3.17 | 5/5/5/5 | 5/5/5/5 | — |
| 3.18 | 4/4/5/4 | 5/5/5/5 | `no` exit to prompting and retrieval; hand-broken label |
| 3.19 | 4/5/3/4 | 5/5/5/4 | Trace connected (`records`); re-rendered in the classic look |
| 3.20 | 5/4/3/5 | 5/5/5/5 | Question is `human`; label fixed; classic look |
| 4.1 | 5/3/5/4 | 5/5/5/4 | Router label no longer breaks mid-word |
| 4.2 | 5/5/4/5 | 5/5/5/5 | Product name removed from the sources node and alt text (ADR 0003) |
| 4.3 | 4/4/5/4 | 4/5/5/4 | Hand-broken label |
| 4.4 | 5/4/5/5 | 5/5/5/5 | Hand-broken label |
| 4.5 | 3/5/5/4 | 5/5/5/5 | Both paths pass output checks and the reply returns to the customer; knowledge arrow `reads` |
| 4.6 | 5/5/5/5 | 5/5/5/5 | — |
| 4.7 | 4/5/5/5 | 5/5/5/5 | Canary `unhealthy` exit to automatic rollback |
| 4.9 | 2/4/3/3 | 5/5/5/5 | Risk tier sends high risk to review and low risk straight to merge (the dark lane); scenarios feed validation, never the builder; classic look |
| 4.10 | 5/4/3/5 | 5/5/5/5 | Question is `human`; classic look, kept within the width limit |
| 5.7 | 5/5/3/5 | 5/5/5/5 | Re-rendered in the classic look (no source change) |
| dd-2.2 | 5/5/4/4 | 5/5/5/4 | Plain code is uncoloured, as on the primer page |
| dd-2.4 | 5/5/4/5 | 5/5/5/5 | Same shapes as the primer page (cylinder for data, hexagon for the outcome) |
| dd-3.1 | 5/4/5/5 | 5/5/5/5 | Hand-broken label |
| dd-3.12 | 5/3/5/5 | 5/5/5/5 | Four hand-broken labels |
| dd-3.13-prefix-cache | 5/5/5/5 | 5/5/5/5 | — |
| dd-3.15 | 5/2/5/5 | 5/5/5/5 | Two edge labels overlapped; "read regularly" moved into the node |
| dd-3.15-pass-k | 5/5/5/5 | 5/5/5/5 | — |
| dd-3.17 | 5/5/5/5 | 5/5/5/5 | — |
| dd-3.18-lora | 5/5/5/5 | 5/5/5/5 | — (matrix shapes and the alpha/r scaling checked) |
| dd-3.2 | 5/5/3/5 | 5/5/5/5 | User input is `untrusted`, as on the primer page |
| dd-3.4 | 5/5/5/5 | 5/5/5/5 | — |
| dd-3.4-rrf | 5/5/5/5 | 5/5/5/5 | — (fused order re-derived: D1 0.0325, D3 0.0323, D5 0.0161, D7 0.0159) |
| dd-3.6-hnsw-search | 5/4/3/5 | 5/5/5/5 | Query vector is `data`; hand-broken labels |
| dd-3.6-vector-stores | 4/5/3/4 | 5/5/5/4 | Filter is a box; classes match the primer page |
| dd-3.8-continuous-batching | 5/5/5/5 | 5/5/5/5 | — (static fallback of the 2.7 animation) |
| dd-3.8-paged-kv-cache | 5/5/5/4 | 5/5/5/5 | Free-pool arrow labelled `allocates` |
| dd-3.8-speculative-decoding | 5/5/5/5 | 5/5/5/5 | — |

### Animations

The five animations (README, 0.1, 0.2, 0.3 and 2.7) were captured at rest and mid-run. All five show a
complete frame with motion off, stay within the width limit, use the same colour classes, and agree
with their pages. None was changed. They are the strongest diagrams in the primer: each shows a
process over time that a still picture can't.

## Left for later

- **2.1** now reads as a triangle laid out vertically. A true triangle needs Quality on top with Cost
  and Latency side by side, which Mermaid's layout won't produce with an edge between the two bottom
  corners.
- **4.3:** the output checks still hang from the router, not the response path. Drawing them on each
  provider's response would add three crossing edges for little gain.
- **3.1, 4.3 and dd-3.1** use `human` (grey) for calling applications. Grey elsewhere marks a person,
  or what a person sends and sees. A class for "caller" would need a new colour, so it was left alone.
