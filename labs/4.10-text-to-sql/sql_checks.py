"""Lab 4.10: which checks catch wrong SQL?

A simulated model writes SQL for business questions; every query runs for real against an in-memory
SQLite sales database. Each sample is the correct query, a random slip (runs, wrong), an error (fails),
or a consistent misreading of a business term (runs, wrong, and repeats across samples). Compare one
attempt, retry on error, voting over five candidates, and business definitions (a semantic layer).
Standard library only; seeded.
"""
import datetime as dt, pathlib as _pl, random, sqlite3, sys as _sys
from collections import Counter

SEED = 410
QUESTIONS = 300
P_UNDERSTOOD = {"correct": 0.70, "slip": 0.15, "error": 0.15}            # assumed
P_MISREAD = {"misread": 0.55, "correct": 0.25, "slip": 0.10, "error": 0.10}  # assumed
MISREAD_SHARE = 0.30          # assumed: questions where the model misreads a business term
MISREAD_WITH_DEFS = 0.05      # assumed: the same, with business definitions in the context
MAX_ATTEMPTS, CANDIDATES = 3, 5

rng = random.Random(SEED)

# ---- The database -----------------------------------------------------------------------------------
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, region TEXT, status TEXT, joined TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, amount REAL, channel TEXT);
""")
REGIONS, CHANNELS = ["North", "South", "East", "West"], ["web", "store"]
for i in range(1, 401):
    db.execute("INSERT INTO customers VALUES (?,?,?,?,?)",
               (i, f"Customer {i}", rng.choice(REGIONS), "A" if rng.random() < 0.7 else "C", "2025-01-01"))
start = dt.date(2026, 1, 1)
for i in range(1, 6001):
    day = start + dt.timedelta(days=rng.randrange(181))
    amount = round(rng.uniform(5, 500), 2) * (-1 if rng.random() < 0.08 else 1)   # refunds are negative
    db.execute("INSERT INTO orders VALUES (?,?,?,?,?)",
               (i, rng.randint(1, 400), day.isoformat(), amount, rng.choice(CHANNELS)))
MONTHS = {"January": ("2026-01-01", "2026-02-01"), "February": ("2026-02-01", "2026-03-01"),
          "March": ("2026-03-01", "2026-04-01"), "April": ("2026-04-01", "2026-05-01"),
          "May": ("2026-05-01", "2026-06-01")}

# ---- Question templates: the correct query and three wrong ones ---------------------------------------
REV = "FROM orders o JOIN customers c ON c.id = o.customer_id"
def templates():
    r, ch, (m, (s, e)) = rng.choice(REGIONS), rng.choice(CHANNELS), rng.choice(list(MONTHS.items()))
    return rng.choice([
        (f"How many active customers are in {r}?", {
            "correct": f"SELECT COUNT(*) FROM customers WHERE region = '{r}' AND status = 'A'",
            "slip":    f"SELECT COUNT(*) FROM customers WHERE region = '{r}'",
            "error":   f"SELECT COUNT(*) FROM customers WHERE customer_region = '{r}' AND status = 'A'",
            "misread": f"SELECT COUNT(*) FROM customers WHERE region = '{r}' AND status = 'Active'"}),
        (f"What was revenue in {r} in {m}?", {
            "correct": f"SELECT ROUND(SUM(o.amount), 2) {REV} WHERE c.region = '{r}' AND o.amount > 0 AND o.order_date >= '{s}' AND o.order_date < '{e}'",
            "slip":    f"SELECT ROUND(SUM(o.amount), 2) {REV} WHERE c.region = '{r}' AND o.amount > 0 AND o.order_date BETWEEN '{s}' AND '{e}'",
            "error":   f"SELECT ROUND(SUM(o.revenue), 2) {REV} WHERE c.region = '{r}' AND o.order_date >= '{s}' AND o.order_date < '{e}'",
            "misread": f"SELECT ROUND(SUM(o.amount), 2) {REV} WHERE c.region = '{r}' AND o.order_date >= '{s}' AND o.order_date < '{e}'"}),
        (f"How many {ch} orders were there in {m}?", {
            "correct": f"SELECT COUNT(*) FROM orders WHERE channel = '{ch}' AND order_date >= '{s}' AND order_date < '{e}'",
            "slip":    f"SELECT COUNT(*) FROM orders WHERE channel = '{ch}'",
            "error":   f"SELECT COUNT(*) FROM order WHERE channel = '{ch}' AND order_date >= '{s}'",
            "misread": f"SELECT COUNT(DISTINCT customer_id) FROM orders WHERE channel = '{ch}' AND order_date >= '{s}' AND order_date < '{e}'"}),
        (f"Which region had the most revenue in {m}?", {
            "correct": f"SELECT c.region {REV} WHERE o.amount > 0 AND o.order_date >= '{s}' AND o.order_date < '{e}' GROUP BY c.region ORDER BY SUM(o.amount) DESC LIMIT 1",
            "slip":    f"SELECT c.region {REV} WHERE o.amount > 0 AND o.order_date >= '{s}' AND o.order_date < '{e}' GROUP BY c.region ORDER BY SUM(o.amount) ASC LIMIT 1",
            "error":   f"SELECT s.region FROM sales s WHERE s.month = '{m}' ORDER BY s.revenue DESC LIMIT 1",
            "misread": f"SELECT c.region {REV} WHERE o.order_date >= '{s}' AND o.order_date < '{e}' GROUP BY c.region ORDER BY SUM(o.amount) DESC LIMIT 1"}),
    ])

questions = [templates() for _ in range(QUESTIONS)]

def run(sql):
    try:
        return tuple(db.execute(sql).fetchall())
    except sqlite3.Error:
        return None                                    # the query failed

gold = [run(q["correct"]) for _, q in questions]

# ---- Strategies ---------------------------------------------------------------------------------------
def pick(dist, r):
    x, acc = r.random(), 0.0
    for k, p in dist.items():
        acc += p
        if x < acc:
            return k
    return k

def ask(strategy, misread_share, seed):
    r = random.Random(seed)
    tally = Counter()
    for i, (_, variants) in enumerate(questions):
        dist = P_MISREAD if r.random() < misread_share else P_UNDERSTOOD
        sample = lambda: pick(dist, r)
        if strategy == "one":
            kinds = [sample()]
            results = [run(variants[kinds[0]])]
            answer = results[0]
        elif strategy == "retry":
            kinds, results = [], []
            for _ in range(MAX_ATTEMPTS):
                kinds.append(sample()); results.append(run(variants[kinds[-1]]))
                if results[-1] is not None:
                    break
            answer = results[-1]
        else:                                          # vote over candidates that ran
            kinds = [sample() for _ in range(CANDIDATES)]
            results = [run(variants[k]) for k in kinds]
            ran = [x for x in results if x is not None]
            answer = Counter(ran).most_common(1)[0][0] if ran else None
        tally["calls"] += len(kinds); tally["queries"] += len(results)
        if answer is None:
            tally["none"] += 1
        elif answer == gold[i]:
            tally["correct"] += 1
        else:
            tally["wrong"] += 1
            cause = "misread" if any(k == "misread" and res == answer for k, res in zip(kinds, results)) else "slip"
            tally["wrong_" + cause] += 1
    return tally

ROWS = [("One attempt", "one", MISREAD_SHARE), ("Retry on error (up to 3)", "retry", MISREAD_SHARE),
        ("Vote over 5", "vote", MISREAD_SHARE), ("Retry + business definitions", "retry", MISREAD_WITH_DEFS),
        ("Vote over 5 + business definitions", "vote", MISREAD_WITH_DEFS)]

print(f"{QUESTIONS} questions; the model misreads a business term on {MISREAD_SHARE:.0%} of them "
      f"({MISREAD_WITH_DEFS:.0%} with definitions)\n")
print("| Strategy | Correct | Wrong, but returned confidently | No answer | Model calls per question | Of the wrong answers, from misreadings |")
print("|---|---|---|---|---|---|")
for label, strategy, share in ROWS:
    t = ask(strategy, share, SEED)
    mis = f"{t['wrong_misread'] / t['wrong']:.0%}" if t["wrong"] else "n/a"
    print(f"| {label} | {t['correct'] / QUESTIONS:.0%} | {t['wrong'] / QUESTIONS:.0%} | {t['none'] / QUESTIONS:.0%} "
          f"| {t['calls'] / QUESTIONS:.1f} | {mis} |")

# ---- Sweep: how often the model misreads a term ---------------------------------------------------------
shares = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]
print("\nShare of questions answered correctly as misreadings become more common:\n")
print("| Questions misread | One attempt | Retry on error | Vote over 5 |")
print("|---|---|---|---|")
series = {"One attempt": [], "Retry on error": [], "Vote over 5": []}
for share in shares:
    row = [ask(s, share, SEED)["correct"] / QUESTIONS for s in ("one", "retry", "vote")]
    for k, v in zip(series, row):
        series[k].append(v)
    print(f"| {share:.0%} | " + " | ".join(f"{v:.0%}" for v in row) + " |")

_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent.parent))
from chart import line_chart
CHART_PATH = _pl.Path(__file__).with_name("result.svg")
line_chart(CHART_PATH, shares, series, title="Voting fixes slips, not misunderstandings",
           xlabel="Questions where the model misreads a business term", ylabel="Answered correctly",
           xpercent=True, ypercent=True, ylim=(0, 1.05))
