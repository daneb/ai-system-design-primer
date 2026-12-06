"""Lab 3.20: when does a knowledge graph beat plain top-k retrieval?

A synthetic company directory is split into one-sentence chunks. Three kinds of question:
lookup (one chunk), two-hop (two chunks; the second doesn't name what the question names) and
list-all (every company in a city). Plain retrieval ranks chunks by BM25-style word overlap and keeps
the top 5: a lexical stand-in for vector search, which fails the same way when the bridging entity
isn't in the question. Graph retrieval walks up to two hops from the names in the question. The graph
is built by an extraction model that misses each relationship with some probability.
Standard library only; seeded.
"""
import math, pathlib as _pl, random, re, sys as _sys
from collections import Counter, defaultdict

SEED = 320
TOP_K = 5                 # plain retrieval keeps this many chunks
GRAPH_CAP = 12            # graph retrieval returns at most this many chunks
TOKENS_PER_CHUNK = 60     # assumed
ROUTER_ACCURACY = 0.95    # assumed: how often the router picks the right retriever
MAIN_MISS = 0.10          # main run: share of relationships the extraction model misses
QUESTIONS_PER_KIND = 200

rng = random.Random(SEED)

# ---- The directory -------------------------------------------------------------------------------
SYL = ["ka", "lo", "mi", "ra", "te", "su", "no", "vi", "da", "ze", "po", "li", "ma", "ri", "to", "ne"]
def name(parts):
    return "".join(rng.choice(SYL) for _ in range(parts)).capitalize()

def unique(make, n):
    out = set()
    while len(out) < n:
        out.add(make())
    return sorted(out)

cities = unique(lambda: name(3), 12)
companies = unique(lambda: f"{name(2)} {rng.choice(['Labs', 'Systems', 'Foods', 'Energy', 'Logistics', 'Health'])}", 120)
people = unique(lambda: f"{name(2)} {name(3)}", 240)

chunks = []               # (text, (subject, relation, object) or None)
def add(text, triple):
    chunks.append((text, triple))

based_in = {}
for c in companies:
    based_in[c] = rng.choice(cities)
    add(f"{c} is based in {based_in[c]}.", (c, "based_in", based_in[c]))
    add(f"{c} was founded in {rng.randint(1960, 2022)}.", None)
leader = {}
for c, p in zip(companies, people[:120]):
    leader[p] = c
    add(f"{p} leads {c}.", (p, "leads", c))
for p in people[120:]:
    c = rng.choice(companies)
    add(f"{p} works at {c} as an {rng.choice(['engineer', 'analyst', 'accountant'])}.", (p, "works_at", c))
for a, b in rng.sample([(a, b) for a in companies for b in companies if a != b], 36):
    add(f"{a} acquired {b}.", (a, "acquired", b))

entities = cities + companies + people
chunk_of = {triple: i for i, (_, triple) in enumerate(chunks) if triple}

# ---- Questions, each with the chunks it needs ------------------------------------------------------
lookups = [(f"Where is {c} based?", {chunk_of[(c, 'based_in', based_in[c])]}, "lookup")
           for c in rng.sample(companies, QUESTIONS_PER_KIND // 2)] * 2
two_hop = []
for p in rng.sample(sorted(leader), QUESTIONS_PER_KIND // 2):
    c = leader[p]
    need = {chunk_of[(p, "leads", c)], chunk_of[(c, "based_in", based_in[c])]}
    two_hop.append((f"In which city is the company led by {p} based?", need, "two-hop"))
two_hop *= 2
by_city = defaultdict(set)
for c, city in based_in.items():
    by_city[city].add(chunk_of[(c, "based_in", city)])
list_all = [(f"Which companies are based in {city}?", by_city[city], "list-all")
            for city in [rng.choice(cities) for _ in range(QUESTIONS_PER_KIND)]]
questions = lookups + two_hop + list_all
KINDS = ["lookup", "two-hop", "list-all"]

# ---- Plain retrieval: BM25-style word overlap, top k ------------------------------------------------
WORD = re.compile(r"[A-Za-z]+")
docs = [Counter(w.lower() for w in WORD.findall(t)) for t, _ in chunks]
df = Counter(w for d in docs for w in d)
N = len(docs)
avg_len = sum(sum(d.values()) for d in docs) / N
def bm25(query_words, d, k1=1.2, b=0.75):
    length = sum(d.values())
    s = 0.0
    for w in query_words:
        if w in d:
            idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * d[w] * (k1 + 1) / (d[w] + k1 * (1 - b + b * length / avg_len))
    return s

def plain(question):
    q = [w.lower() for w in WORD.findall(question)]
    scores = sorted(((bm25(q, d), -i) for i, d in enumerate(docs)), reverse=True)
    return {-i for s, i in scores[:TOP_K] if s > 0}

# ---- Graph retrieval ---------------------------------------------------------------------------------
def build_graph(miss, seed):
    r = random.Random(seed)
    edges = defaultdict(list)                      # entity -> [(neighbour, chunk id)]
    for i, (_, triple) in enumerate(chunks):
        if triple and r.random() >= miss:          # the extraction model found this relationship
            s, _, o = triple
            edges[s].append((o, i)); edges[o].append((s, i))
    return edges

def graph_retrieve(question, edges):
    seeds = [e for e in entities if e in question]
    q = [w.lower() for w in WORD.findall(question)]
    found, frontier, seen = {}, seeds, set(seeds)
    for hop in (1, 2):
        nxt = []
        for e in frontier:
            for nb, cid in edges.get(e, []):
                found.setdefault(cid, hop)
                if nb not in seen:
                    seen.add(nb); nxt.append(nb)
        frontier = nxt
    ranked = sorted(found, key=lambda cid: (found[cid], -bm25(q, docs[cid])))   # nearer first, then overlap
    return set(ranked[:GRAPH_CAP])

def evaluate(miss, seed=SEED):
    edges = build_graph(miss, seed)
    r = random.Random(seed + 1)
    stats = {m: {k: [0, 0] for k in KINDS} for m in ("Plain top-5", "Graph", "Route", "Both")}
    for question, need, kind in questions:
        p, g = plain(question), graph_retrieve(question, edges)
        right = g if kind != "lookup" else p
        wrong = p if kind != "lookup" else g
        routed = right if r.random() < ROUTER_ACCURACY else wrong
        for m, got in (("Plain top-5", p), ("Graph", g), ("Route", routed), ("Both", p | g)):
            stats[m][kind][0] += need <= got
            stats[m][kind][1] += len(got)
    return stats

# ---- Main run ------------------------------------------------------------------------------------------
n_triples = sum(1 for _, t in chunks if t)
print(f"Directory: {len(chunks)} chunks ({n_triples} hold a relationship), {len(entities)} entities; "
      f"{QUESTIONS_PER_KIND} questions of each kind\n")
main = evaluate(MAIN_MISS)
print(f"Extraction misses {MAIN_MISS:.0%} of relationships. Share of questions with every needed chunk retrieved:\n")
print("| Retriever | Lookup | Two-hop | List-all | Chunks per question | Model calls to build the index |")
print("|---|---|---|---|---|---|")
for m, row in main.items():
    per = sum(row[k][1] for k in KINDS) / len(questions)
    build = "0" if m == "Plain top-5" else f"{n_triples} (one per chunk)"
    print(f"| {m} | " + " | ".join(f"{row[k][0] / QUESTIONS_PER_KIND:.0%}" for k in KINDS)
          + f" | {per:.1f} (~{per * TOKENS_PER_CHUNK:,.0f} tokens) | {build} |")

# ---- Sweep: how graph quality limits the graph --------------------------------------------------------
misses = [0.0, 0.05, 0.10, 0.20, 0.30, 0.40]
print("\nGraph retrieval as the extraction model misses more relationships (share answered):\n")
print("| Missed relationships | Graph, two-hop | Graph, list-all | Plain, two-hop |")
print("|---|---|---|---|")
two, lst, flat = [], [], []
for m in misses:
    s = evaluate(m)                      # same seed: a higher miss rate drops a superset of edges
    two.append(s["Graph"]["two-hop"][0] / QUESTIONS_PER_KIND)
    lst.append(s["Graph"]["list-all"][0] / QUESTIONS_PER_KIND)
    flat.append(s["Plain top-5"]["two-hop"][0] / QUESTIONS_PER_KIND)
    print(f"| {m:.0%} | {two[-1]:.0%} | {lst[-1]:.0%} | {flat[-1]:.0%} |")

_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent.parent))
from chart import line_chart
CHART_PATH = _pl.Path(__file__).with_name("result.svg")
line_chart(CHART_PATH, misses, {"Graph, two-hop": two, "Graph, list-all": lst, "Plain top-5, two-hop": flat},
           title="A graph is only as good as its extraction", xlabel="Relationships the extraction model missed",
           ylabel="Questions fully answered", xpercent=True, ypercent=True, ylim=(0, 1.05))
