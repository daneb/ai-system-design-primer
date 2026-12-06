# Pattern catalogue research (2026-12-06)

Phase A of the pattern-catalogue plan: which AI architecture patterns the providers and the
literature name, how many independent sources describe each one, what the evidence says, and where
the primer already teaches it. This note is a record of what was read on 2026-12-06. It is not
reader-facing; the catalogue page (5.7) and the new sections will be written from it.

## Method

- **Providers:** read each provider's own pattern pages for retrieval (RAG) and for agents.
- **Literature:** read the primary paper for each named technique, plus independent evaluations
  where they exist.
- **Repository audit:** grep the primer and deep dives for every pattern name, so the catalogue
  indexes what is taught and the gaps are real.
- **Confirmation:** a claim is confirmed only if it was read verbatim in its source. Several pages
  were read only in part (long pages were truncated after about 40,000 characters). Anything that
  came from a summary of the unread part is marked **[summary]** and listed under
  [Not verified](#not-verified).

## What the providers publish

### Retrieval

| Source | What it names | Notes |
|---|---|---|
| Microsoft, Azure Architecture Center RAG guide (updated 2026-07 to 2026-11) | Chunking: fixed-size with overlap, sentence-based, semantic, custom code, language-model augmentation, document layout analysis, graph-based, prebuilt and custom models. Search: vector, full-text, hybrid, manual multiple queries. Query translation: augmentation, decomposition, rewriting, HyDE. Reranking: cross-encoder, language model, RRF, semantic ranking. | The most complete provider taxonomy. Says retrieval tunes for recall and reranking for precision. Recommends agentic RAG for multistep reasoning and choosing sources at run time. GraphRAG appears only as a chunking tool. |
| AWS, *RAG options and architectures* (Oct 2024) | Managed options in order of preference, then custom retrievers. Hybrid search is named only as a feature of two vector stores. One graph option (Neptune Analytics), which runs vector search inside graph traversals. | A product-selection guide, not a pattern taxonomy. |
| Google Cloud, RAG reference architectures | Architectures by product, plus a GraphRAG architecture on Spanner Graph. | GraphRAG serving: embed the query, run vector search for graph nodes, traverse the graph, rerank, generate. Use it when the data is highly interconnected; otherwise plain RAG may be enough. Warns that generic entity extraction may not suit niche domains such as healthcare. |
| Fowler and Subramaniam, *Emerging patterns in building GenAI products* (25 Feb 2025) | Direct Prompting, Evals, Embeddings, RAG, Hybrid Retriever, Query Rewriting, Reranker, Guardrails, Fine Tuning. | Its "limitation → pattern" table: inefficient retrieval → Hybrid Retriever; a minimal user query → Query Rewriting; context bloat → Reranker; gullibility → Guardrails. This matches the 3.4 deep dive's table. It says relational questions are better served by SQL than by embeddings, and reports that a code graph beat embeddings for legacy-code work. |
| OpenAI, *Optimizing LLM accuracy* | Prompting first, then RAG, then fine-tuning. Many large deployments use only prompting and RAG. | Already reflected in 2.6. |
| Anthropic, *Contextual retrieval* | Contextual embeddings plus contextual BM25 (keyword search), then reranking. | Already in 3.4. |

**Finding:** the providers agree on the retrieval building blocks:
- chunking;
- enrichment;
- hybrid search with RRF;
- rewriting the query;
- reranking;
- filtering on metadata and permissions;
- an agentic variant.

Only Microsoft names HyDE. Google, AWS and Microsoft each document a graph-based variant, but as
optional, high-cost and for interconnected data. No provider uses the "naive, advanced, modular RAG"
labels; those come from the Gao et al. survey.

### Agents

| Source | Named patterns |
|---|---|
| Google Cloud, *Choose a design pattern for your agentic AI system* (no date shown) | Single agent; ReAct; human-in-the-loop. Multi-agent: sequential, parallel, loop, review and critique, iterative refinement, coordinator, hierarchical task decomposition, swarm. Sequential and parallel use fixed logic; coordinator, hierarchical and swarm are directed by a model. Start with a single agent. |
| Microsoft, *AI agent orchestration patterns* (updated 2026-12-04) | Sequential, concurrent, group chat, handoff, Magentic. A three-level ladder: direct model call, single agent with tools, multi-agent. Use the lowest level that reliably meets the need. Keep group chats to three agents or fewer. |
| AWS, *Agentic AI patterns and workflows* | The pages read were introductions only. They describe agent patterns, LLM workflows and agentic workflow patterns, and contrast multi-agent collaboration (peers, emergent behaviour) with workflow agents (central coordinator). The named list was not retrieved this time; the AWS names already in 5.3 were checked on 2026-11-02. |
| Anthropic, *Building effective agents*; OpenAI, *A practical guide to building agents* | Already in 3.9 and 5.3. |
| Liu et al. (CSIRO Data61), *Agent design pattern catalogue*, arXiv 2405.10467 v4 (Nov 2024) | 18 patterns. Passive and proactive goal creator; prompt/response optimiser; RAG; one-shot and incremental model querying; single-path and multi-path plan generator; self-, cross- and human reflection; voting-, role- and debate-based cooperation; multimodal guardrails; tool/agent registry; agent adapter; agent evaluator. The grouping is from a **[summary]**. |
| Beurer-Kellner et al. (Invariant Labs, IBM, ETH Zurich, Google, Microsoft and others), arXiv 2506.08837 (June 2025) | Six patterns that resist prompt injection: Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization. Premise: once an agent has read untrusted input, constrain it so that input cannot trigger a consequential action. |
| Gulli, *Agentic Design Patterns* (Springer, Oct 2025) | 21 chapters, one per pattern. Confirmed titles: Prompt Chaining, Routing, Parallelization, Reflection, Tool Use, Planning, Multi-Agent, Memory Management, Reasoning Techniques, Guardrails/Safety. These come from draft outlines; the final table of contents was not read. |

**Finding:** the agent patterns have converged. Every provider teaches the same three things:
- the same fixed-path workflows: chain, route, fan out, review loop;
- one model-led loop;
- a few multi-agent topologies.

Each also advises starting with the simplest rung. The primer already teaches almost all of them
(see the audit below).

## What the literature says

### Retrieval variants

| Technique | Primary source | Evidence |
|---|---|---|
| HyDE: embed a hypothetical answer written by a model | Gao, Ma, Lin and Callan, ACL 2023 | Much better than an unsupervised retriever; close to a fine-tuned retriever. Lost to BM25 or a fine-tuned retriever on some datasets. Figures from a third-party summary. |
| Late chunking: embed the whole document, then pool each chunk | Günther et al. (Jina AI), arXiv 2409.04701, v3 July 2025 | No training needed. Chunks keep context ("its" still links to "Berlin"). Gains are largest on long documents. Needs an embedding model that takes long input. Single-vendor research. |
| Late interaction (one vector per token) | Khattab and Zaharia, ColBERT, SIGIR 2020 | Quality close to a cross-encoder at the cost of much more storage. |
| Multi-query with RRF ("RAG-Fusion") | Rackauckas 2024 (not found); described by later papers | Raises recall on short or ambiguous queries. A 2026 industry evaluation questions whether answer quality improves, and notes the added latency and redundancy. |
| Hierarchical summary tree (RAPTOR) | Sarthi et al., ICLR 2024 | Retrieves from every level of a tree of cluster summaries. Reported +20 points absolute on QuALITY with GPT-4; the table needs checking. In Han et al. (below), slightly above plain RAG on MultiHop-RAG (68.78 vs 67.02). |
| GraphRAG (entity graph plus community summaries) | Edge et al. (Microsoft), arXiv 2404.16130, v2 Feb 2025 | Better comprehensiveness and diversity on "global" sense-making questions over corpora of about 1 million tokens. Built for query-focused summarisation, not fact lookup. |

### Does graph retrieval help? Independent evaluations

- **Han et al., *RAG vs. GraphRAG: a systematic evaluation*** (Michigan State, Oregon, Meta, IBM and
  others; arXiv 2502.11371 v3, March 2026).
  - Accuracy on MultiHop-RAG with an 8B generator:
    - plain RAG 67.02;
    - knowledge-graph triples only 41.24;
    - community GraphRAG (local) 69.01;
    - HippoRAG2 70.27.
  - Plain RAG wins on single-hop questions (NQ F1 64.78 vs 63.01) and on detail-oriented questions.
  - Global GraphRAG collapses on questions with no answer in the corpus (19.27 vs 96.01).
  - Graphs help with comparison and time-based questions.
  - The authors recommend routing each query to RAG or GraphRAG, or combining both retrievals.
  - Confirmed verbatim. **[summary]**: build-time figures (RAG 135 s vs GraphRAG 5,560–7,702 s) and
    a result that plain RAG given the same token budget matches community GraphRAG (71.01 vs 71.17).
- **Xiang et al., *When to use graphs in RAG* (GraphRAG-Bench)** (Xiamen, Hong Kong PolyU; arXiv
  2506.05690 v3, Feb 2026).
  - Confirmed verbatim: it asks when graph structure gives a measurable benefit, across fact
    retrieval, complex reasoning, contextual summarisation and creative generation.
  - **[summary]**: RAG with reranking wins on fact retrieval; GraphRAG wins on complex reasoning and
    summarisation. Some graph systems use 40 to 400 times more tokens per query.

**Finding:** the evidence supports teaching GraphRAG as a frontier pattern with a narrow fit. Use it
for multi-hop, comparison and corpus-wide "themes" questions. It costs much more to build, and plain
retrieval (especially with a matched token budget) is as good or better for fact lookup. "Route
between them" is the practical recommendation from both evaluations.

### Structured data (text-to-SQL)

- **Spider 2.0** (Lei et al., ICLR 2025 oral) tested enterprise workflows: 632 tasks on real
  warehouses.
  - The best agent solved 21.3%.
  - The same setup scored 91.2% on Spider 1.0 and 73.0% on BIRD.
  - Classic text-to-SQL methods reached 5.68% on Spider 2.0-Lite.
  
  Benchmark scores on clean academic schemas overstate enterprise accuracy.
- **Google Cloud** (May 2025 blog) recommends:
  - retrieving the relevant tables and columns;
  - adding business examples and sample data;
  - asking a clarifying question when a question is ambiguous;
  - generating several candidate queries, running them, and taking the most common result;
  - filtering out queries that error or return nothing, then having a model judge whether the SQL
    answers the question.
- **Google researchers** (arXiv 2501.12372) report that having every relevant table and column in
  the context is required for high-quality SQL.
- **AWS and Microsoft** text-to-SQL guidance was not found this time. Look for it before writing 3.20.

### Long documents

- **Chang et al., *BooookScore*** (ICLR 2024).
  - Hierarchical merging (summarise chunks, then merge the summaries) gives more coherent summaries.
  - Incremental updating (keep a running summary) keeps more detail, and annotators sometimes
    preferred it.
  - Larger chunks help incremental updating, not merging.

  This is the evidence for map-reduce and refine summarisation.

### Agent patterns not yet in the primer

- **Code as action.**
  - *CodeAct* (Wang et al., 2024): the agent writes Python that calls tools, not one JSON tool call
    per step.
  - Across 17 models it reported up to 20% higher success. The venue is unclear (ICML or ICLR 2024
    listings).
  - Code-Then-Execute (Beurer-Kellner et al.) is the security version of the same idea.
- **Reflexion** (Shinn et al., 2023): not read this time.

## Audit: what the primer already teaches

Matched against `docs/` on 2026-12-06.

- **Already taught:**
  - retrieval: hybrid search, RRF, rewriting the query, reranking, contextual retrieval, small
    chunks returning their parent, agentic retrieval, corrective RAG and Self-RAG (3.4, 3.5);
  - agents: all workflow patterns, ReAct, Magentic, handoff and group chat (3.9, 3.10);
  - security: Dual LLM, plan-then-execute and LLM map-reduce (2.4, 3.17).
- **In a deep dive only:** HyDE and GraphRAG (a passing mention in the 3.4 deep dive);
  plan-then-execute (3.17 and 3.19 deep dives).
- **Not taught:** late chunking, late interaction (ColBERT), multi-query with fusion, RAPTOR,
  community GraphRAG, text-to-SQL as a pattern, long-document summarisation (merging vs
  incremental), code as action, swarm, debate-based cooperation.

## Candidate pattern list

"Sources" counts independent sources that name or describe the pattern. Two or more makes it a
candidate for the stable core (STYLE.md, research method step 3).

### Retrieval

| Pattern | Problem it solves | Sources | Maturity | Home |
|---|---|---|---|---|
| Retrieve, then generate (RAG) | The model lacks private or recent knowledge | Lewis et al.; all five providers; Fowler; Gulli | Stable | 3.4 |
| Structure-aware chunking | Chunks split ideas or lose tables | Azure; AWS; Fowler; Google | Stable | 3.4 |
| Contextual chunk enrichment | A chunk loses its document's context | Anthropic; Azure (enrichment phase) | Stable concept | 3.4 |
| Small chunks, return the parent | Precise matching but a too-small answer passage | Azure (boundary/structure); framework docs | Stable concept | 3.4 |
| Late chunking | Chunk embeddings lose document context | Günther et al. only | Frontier | 3.4 deep dive (new) |
| Hybrid search and RRF | Embeddings miss exact identifiers | Fowler; Azure; Anthropic; AWS | Stable | 3.4 |
| Query rewriting and augmentation | Short, vague or conversational queries | Fowler; Azure | Stable | 3.4 |
| Query decomposition | A compound question needs several lookups | Azure; Google (coordinator); 3.5 sources | Stable | 3.4, 3.5 |
| Multi-query with fusion | One phrasing misses relevant passages | Fowler (rewriting into several queries); RAG-Fusion | Stable concept; benefit disputed | 3.4 deep dive (new) |
| HyDE | Questions and passages are worded differently | Gao et al.; Azure | Frontier | 3.4 deep dive |
| Reranking | Many candidates, low precision | Fowler; Azure; Google; Anthropic | Stable | 3.4 |
| Late interaction (multi-vector) | One vector per passage loses detail | Khattab and Zaharia; Fowler (footnote) | Frontier | 3.6 deep dive (new) |
| Permission-aware filtering | Users retrieve documents they may not see | Azure; AWS; 4.2 | Stable | 3.4, 4.2 |
| Agentic retrieval | The next lookup depends on the last result | Azure; Google; AWS; Anthropic | Frontier | 3.5 |
| Corrective and self-checking retrieval | Weak results used without checking | Self-RAG; CRAG; Azure | Frontier | 3.5 |
| Hierarchical summary tree | Questions need detail at several levels | Sarthi et al.; evaluated by Han et al. | Frontier | 3.20 (new) |
| GraphRAG and knowledge graphs | Multi-hop and corpus-wide questions | Edge et al.; Google; AWS; Azure; Han et al.; Xiang et al. | Frontier | 3.20 (new) |
| Text-to-SQL | The answer is in a database, not a document | Spider 2.0; Google; Fowler (remark) | Frontier | 3.20 (new), 4.10 |
| Long context instead of retrieval | Small, stable corpus | Anthropic; Google; OpenAI | Stable concept | 2.3 |

### Context and memory

Already taught in 3.3, 3.11 and 3.13; the catalogue only indexes these.
- compaction and context editing;
- sub-agent isolation;
- just-in-time retrieval;
- memory types;
- prompt caching and semantic caching.

### Workflows (code decides the path)

Already taught in 3.9; sources are Anthropic, Google, Microsoft, AWS and Gulli.
- prompt chaining / sequential;
- routing;
- parallelization / concurrent / fan-out;
- evaluator-optimizer / review and critique / reflection;
- loop with exit condition;
- iterative refinement.

### Agents (the model decides the path)

| Pattern | Sources | Home |
|---|---|---|
| Tool loop / ReAct | Yao et al.; Google; Anthropic; OpenAI | 3.9 |
| Plan-and-execute | CSIRO (plan generators); Gulli (planning); Beurer-Kellner (security) | 3.9 deep dive (add); 2.4 |
| Reflection (self, cross, human) | CSIRO; Gulli; Google (review and critique) | 3.9 |
| Code as action | CodeAct; Beurer-Kellner (Code-Then-Execute) | 3.9 or 3.19 deep dive (new) |
| Human-in-the-loop checkpoint | Google; CSIRO; Microsoft; 2.2 | 2.2 |

### Multi-agent

| Pattern | Sources | Home |
|---|---|---|
| Orchestrator-workers / coordinator / manager | Anthropic; Google; OpenAI; Microsoft (Magentic); AWS | 3.9, 3.10 |
| Hierarchical decomposition | Google; 2.5 sources | 3.10 |
| Handoff | OpenAI; Microsoft | 3.10 |
| Group chat | Microsoft | 3.10 |
| Swarm / peer collaboration | Google; AWS (multi-agent collaboration) | 3.10 deep dive (add the name) |
| Debate and voting | CSIRO; Anthropic (voting) | 3.9 (voting); debate is speculative |
| Tool and agent registry | CSIRO; 3.10 sources | 3.10 |

### Safety, cost and quality

Already taught; the catalogue only indexes these.
- **Safety** (2.4, 3.2, 3.12, 3.17): guardrails on input and output; Beurer-Kellner's six
  patterns; sandbox; least privilege.
- **Cost and latency** (2.1, 2.7, 3.8, 3.13, 3.14): model routing and cascades, caching, batch,
  streaming, speculative decoding.
- **Quality and release** (3.15, 3.16, 4.7): evals, model as judge, pass^k, canary and shadow
  release, tracing.

### Document processing

| Pattern | Sources | Home |
|---|---|---|
| Structured extraction with schema validation | 0.3 sources; 4.4 | 0.3, 4.4 |
| Map-reduce and refine summarisation | BooookScore; framework docs | 2.3 deep dive (new) |

## What this changes in the plan

1. **The agent family needs indexing, not new pages.** Agents are as well covered as retrieval. The
   new agent material is small:
   - code as action;
   - plan-and-execute as a capability, not only as a security pattern;
   - the name "swarm";
   - Google's agent names added to 5.3.
2. **3.20 is justified,** with an evidence-led framing: graphs and SQL help on specific question
   types and cost more; route queries between plain retrieval and graph or database lookups.
   Spider 2.0 supplies the reality check for text-to-SQL.
3. **The 3.4 additions are small:** late chunking, multi-query with fusion and late interaction, in
   the deep dives. Each is single-source or disputed, so each is labelled frontier.
4. **5.3 can gain the Google agent names now.** The CSIRO catalogue could be a new column, since it
   is primary and read.

## Not verified

Add these to PLAN.md verification debt when the sections are written.

- **Han et al.:** the cost table, the matched-token-budget result and the summarisation section.
  These come from a summary of the unread part of the paper.
- **GraphRAG-Bench:** all result numbers and the token-per-query table (summary only).
- **RAPTOR:** the QuALITY table (the extraction's caption and content don't match).
- **HyDE:** per-dataset figures (from a third-party summary).
- **RAG-Fusion:** the primary paper wasn't found. **Reflexion:** not read.
- **CodeAct:** the venue (ICML vs ICLR 2024).
- **Fowler:** the later sections (Query Rewriting, Reranker, Guardrails, Fine Tuning) were read
  only through a summary.
- **CSIRO:** the grouping of the 18 patterns.
- **Gulli:** the final chapter titles.
- **AWS:** the named agentic pattern list (pages returned introductions only). AWS and Microsoft
  text-to-SQL guidance was not searched successfully.
- **Lakshmanan and Hapke:** still not read (32 patterns, O'Reilly, Oct 2025).

## Sources read

- Microsoft: [RAG solution design guide](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide), [chunking phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase), [information retrieval phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-information-retrieval), [AI agent orchestration patterns](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
- AWS: [RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html), [custom retrievers](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/rag-custom-retrievers.html), [agentic AI patterns](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/introduction.html), [multi-agent collaboration](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/multi-agent-collaboration.html)
- Google Cloud: [RAG reference architectures](https://docs.cloud.google.com/architecture/rag-reference-architectures), [GraphRAG on Spanner Graph](https://docs.cloud.google.com/architecture/gen-ai-graphrag-spanner), [choose an agentic design pattern](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system), [techniques for improving text-to-SQL](https://cloud.google.com/blog/products/databases/techniques-for-improving-text-to-sql)
- OpenAI: [Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- Practitioners: [Emerging patterns in building GenAI products](https://martinfowler.com/articles/gen-ai-patterns/) (Subramaniam and Fowler, 2025)
- Papers:
  - [Agent design pattern catalogue](https://arxiv.org/abs/2405.10467) (Liu et al., 2024)
  - [Design patterns for securing LLM agents against prompt injections](https://arxiv.org/abs/2506.08837) (Beurer-Kellner et al., 2025)
  - [From local to global: GraphRAG](https://arxiv.org/abs/2404.16130) (Edge et al., 2024)
  - [RAG vs. GraphRAG](https://arxiv.org/abs/2502.11371) (Han et al., 2025)
  - [When to use graphs in RAG](https://arxiv.org/abs/2506.05690) (Xiang et al., 2025)
  - [HyDE](https://aclanthology.org/2023.acl-long.99) (Gao et al., 2023)
  - [Late chunking](https://arxiv.org/abs/2409.04701) (Günther et al., 2024)
  - [ColBERT](https://arxiv.org/abs/2004.12832) (Khattab and Zaharia, 2020)
  - [RAPTOR](https://arxiv.org/abs/2401.18059) (Sarthi et al., 2024)
  - [Spider 2.0](https://arxiv.org/abs/2411.07763) (Lei et al., 2025)
  - [Long context for NL2SQL](https://arxiv.org/abs/2501.12372) (Google, 2025)
  - [BooookScore](https://arxiv.org/abs/2310.00785) (Chang et al., 2024)
  - [CodeAct](https://arxiv.org/abs/2402.01030) (Wang et al., 2024)
