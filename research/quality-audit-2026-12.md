# Quality audit, December 2026

An editorial pass over the primer, read the way a reader meets it: README, then Parts 0 to 5. The
aim was a light, well-made book, not a longer one. The rule: no page grows unless a reader needs
what is added. Every change is in the `editorial-pass` branch, one commit per part.

## Method

Each page was scored twice: once as found and once after editing.

**Counted** (by a script that reuses `scripts/primer.py`'s own definitions):

- **Words:** the reading body counted against the length limit in [STYLE.md](../STYLE.md), excluding Key terms, flashcards and sources.
- **Average and longest sentence,** in prose and bullets (tables and code excluded).
- **Grade:** Flesch–Kincaid grade level, a rough reading-age signal. It flatters bullet lists and punishes technical terms, so treat it as a trend, not a score.

**Judged,** 1 to 5, by reading the page against its job:

| Criterion | 5 means |
|---|---|
| Clarity | Every sentence says one thing; terms are defined before use |
| Flow | Sections build on each other; nothing is said twice; the page follows the template |
| Information | Accurate, current, sourced; every number re-derived where it can be; trade-offs shown |
| Explain-it-after | A busy engineer could explain the idea to a colleague after one read |
| Craft | It reads as a made thing: a good example, a closing decision, flashcards that test understanding |

The judged scores are one reader's judgement. They are most useful as a list of what changed and why.

## Summary

- **50 pages read in full** (README, Parts 0–5); **40 changed.** Deep dives were checked only where a primer change touched them (scope agreed before the pass).
- **Length went down, not up:** budgeted pages went from 37,743 to 37,372 words in total.
- **One factual error fixed:** 3.7 said a 100-case score near 90% is known to within ±8 points. That figure holds at 80%; near 90% it is about ±6 (1.96 × √(0.9 × 0.1 ÷ 100)). The page now shows the working, and 5.1 carries both.
- **A website rendering bug fixed:** sixteen lists had no blank line before them (in 1, 3.20, 4.10, two deep dives and two lab READMEs). GitHub renders them, but Python-Markdown (the MkDocs site) runs them into one paragraph.
- **Every cost, capacity, latency and interval figure in Parts 1–4 was re-derived.** Apart from 3.7, all of them held.
- **The most common fix:** a page's Go deeper line restated its own example's numbers word for word. Now it says what the lab lets you explore.
- **The second most common fix:** the body re-defined terms already defined in Key terms a few lines earlier (3.4, 3.7, 3.8).
- **Structure:** the README now reads in order (why, where to start, contents, method, designs, appendix, then tools), and there is one study guide instead of two that disagreed.

| Judged criterion | Before (mean) | After (mean) |
|---|---|---|
| Clarity | 4.80 | 5.00 |
| Flow | 4.80 | 4.98 |
| Information | 4.94 | 5.00 |
| Explain-it-after | 4.92 | 4.98 |
| Craft | 4.24 | 4.88 |

## Pages

Words are the budgeted reading body; "—" means the page has no limit (README, appendix).

| Page | Words | Limit | Avg sentence | Longest | Grade | Judged (mean) | What changed |
|---|---|---|---|---|---|---|---|
| [README](../README.md) | 2451 → 2427 | — | 10.4 → 10.5 | 42 → 42 | 6.3 | 4.0 → **4.8** | Reordered into reading order (why, where to start, contents, method, designs, appendix, then tools); merged "How this differs" into Motivation; one study guide instead of two that disagreed. |
| [0](../docs/0-orientation/0-orientation.md) | 877 → 723 | 1400 | 13.9 → 14.9 | 27 → 27 | 6.9 | 3.6 → **4.6** | "What this is" now comes before Key terms; second study guide and flashcard how-to replaced by links to the README; risk tables correctly placed in deep dives; trivia flashcard replaced by one on stable vs churning. |
| [0.1](../docs/0-orientation/0.1-tokens-context-and-sampling.md) | 873 → 873 | 1400 | 12.1 → 12.1 | 25 → 25 | 7.3 | 5.0 → **5.0** | No change: already a model page. |
| [0.2](../docs/0-orientation/0.2-inside-a-model-call.md) | 811 → 811 | 1400 | 12.0 → 12.0 | 30 → 30 | 6.8 | 5.0 → **5.0** | No change: arithmetic checked (6.7x cost holds). |
| [0.3](../docs/0-orientation/0.3-tool-calling.md) | 829 → 829 | 1400 | 12.2 → 12.2 | 21 → 21 | 5.9 | 5.0 → **5.0** | No change. |
| [1](../docs/1-method/1-method.md) | 1374 → 1375 | 1400 | 12.5 → 12.2 | 46 → 35 | 6.5 | 4.6 → **5.0** | Arithmetic re-derived and correct. Split the 46-word caching sentence; Step 4 depth questions now link to the component pages that answer them. |
| [2.1](../docs/2-trade-offs/2.1-cost-quality-latency.md) | 638 → 657 | 800 | 11.7 → 11.6 | 34 → 34 | 5.9 | 4.6 → **5.0** | Arithmetic checked. Example now ends with the combined result ($1,050 to $420/day) so the reader sees the decision; Go deeper no longer repeats the lab finding word for word. |
| [2.2](../docs/2-trade-offs/2.2-determinism-vs-autonomy.md) | 648 → 648 | 800 | 12.3 → 12.3 | 29 → 29 | 6.0 | 4.8 → **5.0** | Arithmetic checked. Diagram caption set as a caption; a who-said-it flashcard replaced with one testing the principle. |
| [2.3](../docs/2-trade-offs/2.3-context-vs-retrieval.md) | 629 → 631 | 800 | 14.2 → 14.0 | 26 → 26 | 7.4 | 4.6 → **5.0** | The lab crossover moved from the contracts paragraph (where it did not fit) to the policy-manual case it explains; Go deeper no longer repeats it. |
| [2.4](../docs/2-trade-offs/2.4-capability-vs-security.md) | 670 → 676 | 800 | 15.1 → 15.2 | 30 → 30 | 8.5 | 4.6 → **5.0** | Fixed an ambiguous headline ("most failed 90%" read as the defences failing, not the attacks succeeding); Go deeper and a paper-title flashcard now teach rather than repeat. |
| [2.5](../docs/2-trade-offs/2.5-single-vs-multi-agent.md) | 591 → 578 | 800 | 12.5 → 12.2 | 36 → 36 | 7.3 | 4.8 → **5.0** | Go deeper no longer restates the example numbers. |
| [2.6](../docs/2-trade-offs/2.6-prompt-rag-finetune.md) | 546 → 547 | 800 | 13.2 → 13.2 | 29 → 29 | 7.4 | 5.0 → **5.0** | One garden-path bullet fixed; otherwise unchanged. |
| [2.7](../docs/2-trade-offs/2.7-throughput-vs-latency.md) | 729 → 724 | 800 | 13.8 → 13.7 | 26 → 25 | 7.4 | 4.8 → **5.0** | Go deeper no longer restates the example numbers. Carries two diagrams (static and the batching animation); kept, as the animation shows a process. |
| [3.1](../docs/3-components/3.1-ai-gateway-and-router.md) | 604 → 604 | 800 | 14.1 → 14.1 | 29 → 29 | 8.7 | 5.0 → **5.0** | One flashcard now tests the risk rather than its OWASP number. |
| [3.2](../docs/3-components/3.2-input-guardrails.md) | 629 → 616 | 800 | 12.2 → 12.2 | 27 → 27 | 6.7 | 4.8 → **5.0** | Base-rate arithmetic checked (9%); the Disadvantages bullet no longer repeats the example in full. |
| [3.3](../docs/3-components/3.3-context-engineering.md) | 688 → 681 | 800 | 12.7 → 12.5 | 28 → 26 | 6.9 | 4.8 → **5.0** | Example token totals checked as plausible; Go deeper no longer restates the example. |
| [3.4](../docs/3-components/3.4-retrieval-pipeline.md) | 804 → 775 | 1200 | 12.9 → 12.6 | 30 → 30 | 7.1 | 4.6 → **5.0** | Body no longer re-defines chunk and RRF word for word after Key terms; Go deeper points to the lab instead of restating it. |
| [3.5](../docs/3-components/3.5-agentic-retrieval.md) | 592 → 587 | 800 | 13.4 → 13.3 | 30 → 30 | 6.9 | 4.8 → **5.0** | Go deeper no longer restates the example numbers. |
| [3.6](../docs/3-components/3.6-vector-stores.md) | 674 → 673 | 800 | 12.4 → 12.3 | 31 → 31 | 7.5 | 4.8 → **5.0** | Go deeper no longer restates the example numbers. |
| [3.7](../docs/3-components/3.7-model-layer.md) | 658 → 665 | 800 | 13.6 → 14.2 | 28 → 31 | 7.2 | 4.2 → **5.0** | Fixed an arithmetic error: a 100-case score near 90% is good to about ±6 points, not ±8 (that figure holds at 80%, as in 3.15); working shown. "Calling it" no longer re-defines terms from Key terms and 0.3. Flashcard tests the rule, not who said it. |
| [3.8](../docs/3-components/3.8-serving-internals.md) | 694 → 645 | 800 | 13.7 → 13.8 | 28 → 33 | 8.2 | 4.4 → **5.0** | KV-cache arithmetic re-derived (69 GB, 17 GB, 8.6 GB, seven requests). "Building blocks" no longer repeats the Key terms definitions, only what is new; grouped-query attention explained where it is first used. |
| [3.9](../docs/3-components/3.9-workflows-and-agents.md) | 982 → 969 | 1200 | 12.3 → 12.2 | 35 → 35 | 6.4 | 4.6 → **5.0** | Key terms moved up to sit after the introduction, as on every other page; Go deeper no longer restates the example; flashcard names the patterns, not their author. |
| [3.10](../docs/3-components/3.10-multi-agent-and-protocols.md) | 670 → 660 | 800 | 11.4 → 11.5 | 28 → 23 | 7.0 | 4.8 → **5.0** | The 55k-token figure appeared three times; now once, in the example. Go deeper points to the lab. |
| [3.11](../docs/3-components/3.11-memory.md) | 592 → 578 | 800 | 12.6 → 12.3 | 30 → 26 | 8.4 | 4.6 → **5.0** | Untangled the example's key sentence ("a session by session 50"); Go deeper no longer restates it. |
| [3.12](../docs/3-components/3.12-output-guardrails.md) | 549 → 522 | 800 | 13.2 → 12.9 | 28 → 28 | 7.1 | 4.8 → **5.0** | Shape check points to 0.3 instead of re-explaining structured outputs; an over-long example line fixed; Go deeper points to the lab. |
| [3.13](../docs/3-components/3.13-caching.md) | 600 → 599 | 800 | 13.8 → 13.8 | 30 → 30 | 8.3 | 5.0 → **5.0** | Go deeper points to the lab rather than restating its finding. |
| [3.14](../docs/3-components/3.14-asynchronism.md) | 630 → 623 | 800 | 13.6 → 13.5 | 30 → 30 | 8.3 | 5.0 → **5.0** | Checkpoint arithmetic re-derived (42% and 5% hold). Go deeper points to the lab. |
| [3.15](../docs/3-components/3.15-evals.md) | 757 → 760 | 800 | 12.3 → 12.3 | 22 → 22 | 5.8 | 4.8 → **5.0** | Interval arithmetic checked; long line wrapped; Go deeper points to the lab. |
| [3.16](../docs/3-components/3.16-observability.md) | 645 → 639 | 800 | 12.7 → 12.9 | 30 → 32 | 6.5 | 4.8 → **5.0** | Long line and choppy sentence in the example joined; Go deeper points to the lab. |
| [3.17](../docs/3-components/3.17-security.md) | 819 → 825 | 1200 | 12.2 → 12.3 | 30 → 34 | 7.2 | 4.8 → **5.0** | The Nasr et al. finding now reads the same as in 2.4; Go deeper points to the lab. |
| [3.18](../docs/3-components/3.18-model-adaptation.md) | 629 → 611 | 800 | 12.9 → 12.6 | 33 → 33 | 7.8 | 4.8 → **5.0** | Product names moved out of the prose (ADR 0003); dated closure details stay in the deep dive. Go deeper no longer disagrees with the example (88,000 vs "about 90,000"). |
| [3.19](../docs/3-components/3.19-agent-harness.md) | 700 → 700 | 800 | 12.7 → 12.7 | 27 → 27 | 6.0 | 4.8 → **5.0** | Draft. A relative date ("two-year-old") that would go stale made absolute (2024); long line wrapped. |
| [3.20](../docs/3-components/3.20-graph-and-structured-retrieval.md) | 732 → 739 | 800 | 12.3 → 12.4 | 25 → 25 | 6.7 | 4.6 → **5.0** | Draft. Fixed a list with no blank line before it, which the website (Python-Markdown) renders as one run-on paragraph; the timeout and row limit a flashcard tests are now in the body. |
| [4.1](../docs/4-solved-designs/4.1-llm-inference-api.md) | 1104 → 1101 | 2500 | 14.2 → 14.2 | 34 → 34 | 8.8 | 4.8 → **5.0** | Capacity arithmetic re-derived (9 replicas + 1 spare = 20 accelerators). A product name moved out of the prose to the deep dive. |
| [4.2](../docs/4-solved-designs/4.2-enterprise-rag-assistant.md) | 1768 → 1772 | 2500 | 14.6 → 14.6 | 38 → 38 | 7.8 | 5.0 → **5.0** | Every figure re-derived (cost ladder, ±3-point interval, 0.5 GB of vectors). One vendor-styled phrase made neutral. The diagram alt text names a product (from the .mmd source); left for a diagram pass, as it needs a re-render. |
| [4.3](../docs/4-solved-designs/4.3-enterprise-ai-gateway.md) | 1344 → 1347 | 2500 | 17.2 → 16.7 | 41 → 41 | 9.8 | 4.6 → **5.0** | Arithmetic re-derived (5.8 B tokens/day, 99.997%, 1 GB/day). Split the two longest sentences, both in Step 2. |
| [4.4](../docs/4-solved-designs/4.4-regulated-document-review.md) | 1696 → 1691 | 2500 | 15.7 → 15.4 | 43 → 43 | 8.3 | 4.8 → **5.0** | Cost arithmetic re-derived ($0.52 and $1.24 per document). Split a 43-word sentence; a who-found-what flashcard now tests the lesson. |
| [4.5](../docs/4-solved-designs/4.5-customer-support-agent.md) | 1549 → 1549 | 2500 | 16.4 → 16.4 | 42 → 42 | 9.1 | 5.0 → **5.0** | No change: every figure re-derived and correct (pass^8, cost, concurrency, staffing). |
| [4.6](../docs/4-solved-designs/4.6-coding-agent.md) | 1599 → 1599 | 2500 | 15.0 → 15.0 | 38 → 38 | 8.3 | 5.0 → **5.0** | Cost and review arithmetic re-derived and correct. A finding-recall flashcard reframed around the lesson. |
| [4.7](../docs/4-solved-designs/4.7-eval-and-release-pipeline.md) | 1230 → 1230 | 2500 | 14.8 → 14.8 | 41 → 41 | 7.9 | 5.0 → **5.0** | No change: cost and runtime arithmetic re-derived and correct. |
| [4.8](../docs/4-solved-designs/4.8-unsolved-questions.md) | 528 → 500 | 2500 | 15.1 → 15.1 | 28 → 28 | 7.2 | 4.6 → **5.0** | Removed the text-to-SQL row from the practice list: it is now a solved design (4.10) and sat oddly among the unsolved questions. |
| [4.9](../docs/4-solved-designs/4.9-software-factory.md) | 2044 → 2049 | 2500 | 13.9 → 13.9 | 34 → 34 | 7.5 | 4.4 → **5.0** | Draft. Validation-cost arithmetic re-derived and correct. The DORA bullet said which claims were verified in a confusing way; now clear. Long line wrapped. |
| [4.10](../docs/4-solved-designs/4.10-text-to-sql-analytics.md) | 2018 → 1991 | 2500 | 11.5 → 11.7 | 29 → 31 | 7.0 | 4.6 → **5.0** | Draft. Every figure re-derived (token totals, caching, warehouse cost, adaptive voting, latency) and correct. A table nested inside a bullet, which renders poorly, became one sentence. |
| [5.1](../docs/5-appendix/5.1-numbers.md) | 1574 → 1583 | — | 14.3 → 14.3 | 24 → 24 | 9.8 | 5.0 → **5.0** | Intervals re-derived. The decode bound is now labelled as aggregate throughput, not one user's speed; the 90%-pass-rate interval behind the 3.7 fix added. |
| [5.2](../docs/5-appendix/5.2-cloud-mapping.md) | 3165 → 3165 | — | 12.7 → 12.7 | 39 → 39 | 7.5 | 4.8 → **4.8** | Reference (generated tables). Read for structure; no change. |
| [5.3](../docs/5-appendix/5.3-pattern-crosswalk.md) | 2141 → 2141 | — | 15.7 → 15.7 | 29 → 29 | 8.6 | 4.8 → **4.8** | Reference. Read for structure; no change. |
| [5.4](../docs/5-appendix/5.4-governance-crosswalk.md) | 1121 → 1121 | — | 16.9 → 16.9 | 35 → 35 | 10.2 | 4.8 → **4.8** | Reference. Read for structure; no change. |
| [5.5](../docs/5-appendix/5.5-real-world-architectures.md) | 732 → 732 | — | 9.8 → 9.8 | 28 → 28 | 5.9 | 5.0 → **5.0** | No change; findings agree with the pages that cite them. |
| [5.6](../docs/5-appendix/5.6-glossary.md) | 7248 → 7275 | — | 18.5 → 18.5 | 47 → 47 | 1.0 | 4.6 → **4.6** | Reference. Added grouped-query attention, now used in 3.8. |
| [5.7](../docs/5-appendix/5.7-pattern-catalogue.md) | 3259 → 3259 | — | 13.4 → 13.4 | 28 → 28 | 6.0 | 5.0 → **5.0** | Reference index. Read for structure; no change. |

## Deep dives (counted only)

Deep dives are reference pages with no length limit ([STYLE.md](../STYLE.md#length)). They were not
rewritten in this pass. They were checked where a primer change touched them (2.4's wording on
adaptive attacks now matches the primer), and two had the list-rendering fix. Longest-sentence
figures above 45 words are the best place to start a future pass.

| Deep dive | Words | Avg sentence | Longest | Grade | Tables | External links |
|---|---|---|---|---|---|---|
| [2.1](../docs/deep-dives/2.1-cost-quality-latency.md) | 1008 | 16.8 | 42 | 8.7 | 2 | 11 |
| [2.2](../docs/deep-dives/2.2-determinism-vs-autonomy.md) | 781 | 13.6 | 38 | 7.9 | 0 | 6 |
| [2.3](../docs/deep-dives/2.3-context-vs-retrieval.md) | 993 | 11.7 | 54 | 7.6 | 5 | 10 |
| [2.4](../docs/deep-dives/2.4-capability-vs-security.md) | 1078 | 15.6 | 35 | 10.2 | 1 | 14 |
| [2.5](../docs/deep-dives/2.5-single-vs-multi-agent.md) | 989 | 11.5 | 27 | 9.3 | 4 | 17 |
| [2.6](../docs/deep-dives/2.6-prompt-rag-finetune.md) | 940 | 13.5 | 38 | 8.7 | 3 | 8 |
| [2.7](../docs/deep-dives/2.7-throughput-vs-latency.md) | 1133 | 16.9 | 51 | 11.2 | 3 | 25 |
| [3.1](../docs/deep-dives/3.1-ai-gateway-and-router.md) | 1601 | 14.4 | 57 | 10.2 | 6 | 5 |
| [3.2](../docs/deep-dives/3.2-input-guardrails.md) | 1572 | 14.5 | 41 | 8.5 | 6 | 7 |
| [3.3](../docs/deep-dives/3.3-context-engineering.md) | 836 | 8.7 | 23 | 7.1 | 4 | 17 |
| [3.4](../docs/deep-dives/3.4-retrieval-pipeline.md) | 2964 | 14.8 | 46 | 8.3 | 5 | 34 |
| [3.5](../docs/deep-dives/3.5-agentic-retrieval.md) | 952 | 12.3 | 44 | 8.9 | 4 | 18 |
| [3.6](../docs/deep-dives/3.6-vector-stores.md) | 2232 | 15.3 | 51 | 8.4 | 6 | 24 |
| [3.7](../docs/deep-dives/3.7-model-layer.md) | 880 | 14.9 | 44 | 9.7 | 3 | 15 |
| [3.8](../docs/deep-dives/3.8-serving-internals.md) | 1774 | 14.2 | 47 | 7.7 | 3 | 29 |
| [3.9](../docs/deep-dives/3.9-workflows-and-agents.md) | 2262 | 14.1 | 56 | 8.7 | 6 | 43 |
| [3.10](../docs/deep-dives/3.10-multi-agent-and-protocols.md) | 1025 | 8.6 | 18 | 9.5 | 6 | 29 |
| [3.11](../docs/deep-dives/3.11-memory.md) | 934 | 11.4 | 39 | 10.1 | 4 | 14 |
| [3.12](../docs/deep-dives/3.12-output-guardrails.md) | 1489 | 15.5 | 47 | 8.8 | 5 | 11 |
| [3.13](../docs/deep-dives/3.13-caching.md) | 1230 | 15.2 | 41 | 8.6 | 3 | 11 |
| [3.14](../docs/deep-dives/3.14-asynchronism.md) | 872 | 17.1 | 50 | 11.4 | 3 | 14 |
| [3.15](../docs/deep-dives/3.15-evals.md) | 2076 | 14.0 | 44 | 7.5 | 6 | 17 |
| [3.16](../docs/deep-dives/3.16-observability.md) | 846 | 4.6 | 7 | 14.2 | 6 | 9 |
| [3.17](../docs/deep-dives/3.17-security.md) | 2049 | 12.6 | 39 | 8.5 | 5 | 18 |
| [3.18](../docs/deep-dives/3.18-model-adaptation.md) | 1174 | 15.6 | 38 | 9.1 | 3 | 19 |
| [3.19](../docs/deep-dives/3.19-agent-harness.md) | 2531 | 12.6 | 35 | 8.7 | 7 | 34 |
| [3.20](../docs/deep-dives/3.20-graph-and-structured-retrieval.md) | 2879 | 10.4 | 30 | 7.6 | 6 | 27 |
| [4.2](../docs/deep-dives/4.2-enterprise-rag-assistant.md) | 364 | 10.4 | 16 | 6.6 | 2 | 0 |

## Left for later

- **Diagram alt text names products** in 4.2 (from `images/src/4.2-enterprise-rag-assistant.mmd`). Changing it needs a re-render with Node (`scripts/diagrams.py render`), so it was left out of a text-only pass.
- **2.7 carries two diagrams** (the static one and the batching animation). STYLE.md asks for one. Both were kept, because the animation shows a process changing over time.
- **Deep-dive sentence length.** 2.3, 2.7, 3.1, 3.6, 3.9 and 3.14 each have a sentence of 50 words or more.
