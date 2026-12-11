# Lab 3.20: When does a graph beat plain retrieval?

Supports section [3.20 Retrieval over graphs and structured data](../../docs/3-components/3.20-graph-and-structured-retrieval.md).

**Question:** a company directory is split into one-sentence chunks. Plain top-k search finds the
chunk that names what the question names. Which questions does that miss, does a knowledge graph
built from the same chunks fix them, and how much does it matter that the model building the graph
misses some relationships?

```sh
python3 graph_vs_vector.py
```

Standard library only; seeded; runs in about a second. The directory has 120 companies in 12 cities and
240 people. Each fact is one chunk: who leads or works at a company, where it is based, when it was
founded, and which company it acquired. That is 516 chunks of about 60 tokens each (assumed).

- **Plain retrieval** ranks chunks by word overlap with the question (BM25-style weights) and keeps the
  top 5. It's a lexical stand-in for vector search. Both fail the same way here: the bridging entity
  isn't in the question.
- **Graph retrieval** finds the names in the question, walks up to two hops through the graph, and
  returns up to 12 chunks on the edges it crossed, best word overlap first. The graph is built by an
  extraction model that misses each relationship with some probability (10% in the main run). A
  missed relationship leaves its chunk out of the graph but still in the plain index.
- **Route** sends questions to plain retrieval or the graph, with a router that picks the right one
  95% of the time (assumed). **Both** runs both and keeps every chunk.
- **Questions,** 200 of each kind:
  - *Lookup:* "Where is Kestrel Labs based?" One chunk holds the answer.
  - *Two-hop:* "In which city is the company led by Alice Moyo based?" Two chunks are needed, and the
    second never names Alice.
  - *List-all:* "Which companies are based in Durban?" Every company in that city is needed, about 10.

A question counts as answered only if every chunk it needs was retrieved.

## Prediction (before running)

Plain retrieval will get nearly every lookup and almost no two-hop or list-all question, because the
chunk it needs doesn't share the question's names, and five chunks can't hold ten answers. The graph
will get most two-hop questions, but a two-hop answer needs both edges, so a 10% miss rate should cost
about a fifth of them (0.9² ≈ 0.81). List-all should suffer most, since all ten edges must survive
(0.9¹⁰ ≈ 0.35). Routing should match the better method on each type at fewer chunks than Both.

## Result (run 2026-12-06)

![Line chart: share of questions fully answered as the extraction model misses more relationships. Graph two-hop falls from 100% at no misses to 80% at 10% and 33% at 40%; graph list-all falls from 92% to 22% at 10% and 0% from 20%; plain top-5 stays at 1% on two-hop questions throughout.](result.svg)

With the extraction model missing 10% of relationships:

| Retriever | Lookup | Two-hop | List-all | Chunks per question | Model calls to build the index |
|---|---|---|---|---|---|
| Plain top-5 | 100% | 1% | 10% | 5.0 (~300 tokens) | 0 |
| Graph | 89% | 80% | 22% | 8.5 (~511 tokens) | 396 (one per chunk) |
| Route | 100% | 76% | 21% | 6.8 (~408 tokens) | 396 (one per chunk) |
| Both | 100% | 80% | 39% | 10.8 (~645 tokens) | 396 (one per chunk) |

As the extraction model misses more relationships:

| Missed relationships | Graph, two-hop | Graph, list-all | Plain, two-hop |
|---|---|---|---|
| 0% | 100% | 92% | 1% |
| 5% | 88% | 31% | 1% |
| 10% | 80% | 22% | 1% |
| 20% | 62% | 0% | 1% |
| 30% | 49% | 0% | 1% |
| 40% | 33% | 0% | 1% |

The prediction held for lookups and two-hop questions (80% against 81% predicted), and was too kind to
list-all questions: 22%, not 35%. Two things it missed:

- **One lost edge fails every question about that city,** because they all need the same edges.
- **The biggest city has 14 companies, above the 12-chunk cap,** so even a perfect graph got 92%.

Routing matched the better retriever on each kind, less the 5% it misrouted.

## What it shows

- **Plain retrieval can't follow a chain.** It answered every lookup and 1% of two-hop questions: the
  chunk holding the second step never names what the question names. A bigger k doesn't fix that; a
  link does.
- **The graph's value is capped by its extraction.** Each missed relationship removes a path. At a 10%
  miss rate, two-hop answers fell to 80%; list-all answers, which need every edge, fell to 22%.
- **Lookups don't need the graph, and the graph made them worse:** 89% against 100%. The graph only finds
  what extraction kept. Route lookups to plain retrieval.
- **Using both is the safest, and the most expensive.** Both kept every lookup, matched the graph on
  two-hop and nearly doubled list-all (39%), because plain retrieval recovers chunks the graph lost. It
  sent about twice the tokens of plain retrieval and needed 396 model calls to build the graph.
- **So:** add a graph only for question types your evals show need it. Measure extraction quality as
  its own metric. Route lookups to plain search, and answer list-all and counting questions from a
  table or database when you have one.

## Exercises

1. Raise the plain retriever's k from 5 to 20. Which question kind improves, and why doesn't the other?
2. Add three-hop questions ("the city of the company that acquired the company led by X"). Predict the
   graph's score at a 10% miss rate before running.
3. Replace list-all questions with a SQL-style count over a table of companies. What does it need that
   the graph doesn't, and what does it stop depending on?
