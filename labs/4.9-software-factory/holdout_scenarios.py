"""Lab 4.9: what replaces human review in a software factory, and what it misses.

A factory's agent retries a change until its gates pass, then merges it. A merged change that is
actually wrong is an escaped defect. Each attempt is correct with probability P_CORRECT. A wrong
attempt is one of three kinds:

  ordinary  a bug that a good check can see (most wrong attempts);
  spec gap  the agent misread the intent; checks derived from the same reading pass it;
  gamed     the agent made the visible checks pass without fixing the problem
            (weakened a test, hard-coded the expected value).

Gates, each with a probability of catching each kind (illustrative, stated below):

  visible   tests, types and linters in the repository, which the agent can read and run;
  holdout   end-to-end scenarios stored outside the repository, which the agent cannot see,
            run against service twins and judged by a separate model;
  human     a reviewer reading the diff.

A caught attempt is retried, up to MAX_ATTEMPTS; a change that never passes is abandoned (no merge).
Standard library only; seeded; 200,000 changes per configuration.
"""
import random

N, MAX_ATTEMPTS, SEED = 200_000, 5, 49
P_CORRECT = 0.60                     # an attempt is right first time
KIND = {"ordinary": 0.80, "spec_gap": 0.15, "gamed": 0.05}   # share of wrong attempts
GAMED_IF_EDITABLE = 0.20             # share of wrong attempts that game the checks when tests are editable

# P(gate catches the attempt | kind). Illustrative.
VISIBLE = {"ordinary": 0.70, "spec_gap": 0.0, "gamed": 0.0}
HOLDOUT_HUMAN_WRITTEN = {"ordinary": 0.60, "spec_gap": 0.50, "gamed": 0.60}
HOLDOUT_SAME_MODEL = {"ordinary": 0.60, "spec_gap": 0.05, "gamed": 0.60}   # shared blind spots
HUMAN = {"ordinary": 0.50, "spec_gap": 0.40, "gamed": 0.70}
REVIEW_MIN = 15 * 1.6                # minutes of review per reviewed change (4.6: 15 min x 1.6 rounds)
CHANGES_PER_DAY = 40

CONFIGS = [
    # name, tests editable by the agent, holdout gate, share of merges a human reviews
    ("A  Visible tests only, agent can edit them", True, None, 0.0),
    ("B  Visible tests, locked", False, None, 0.0),
    ("C  B + holdout scenarios (human-written)", False, HOLDOUT_HUMAN_WRITTEN, 0.0),
    ("D  B + holdout scenarios (same model wrote them)", False, HOLDOUT_SAME_MODEL, 0.0),
    ("E  C + human review of a 10% sample", False, HOLDOUT_HUMAN_WRITTEN, 0.10),
    ("F  B + human review of every change (4.6)", False, None, 1.0),
    ("G  C + human review of every change", False, HOLDOUT_HUMAN_WRITTEN, 1.0),
]


def wrong_kind(editable):
    r = random.random()
    if editable:                     # editable tests invite gaming
        if r < GAMED_IF_EDITABLE:
            return "gamed"
        r = random.random()
    return "ordinary" if r < KIND["ordinary"] else "spec_gap" if r < KIND["ordinary"] + KIND["spec_gap"] else "gamed"


def caught(gate, kind):
    return random.random() < gate[kind]


def simulate(editable, holdout, review_share, seed=SEED):
    random.seed(seed)
    merged = escaped = attempts = reviewed = 0
    escaped_kinds = {"ordinary": 0, "spec_gap": 0, "gamed": 0}
    for _ in range(N):
        for _ in range(MAX_ATTEMPTS):
            attempts += 1
            ok = random.random() < P_CORRECT
            kind = None if ok else wrong_kind(editable)
            human = random.random() < review_share
            if not ok and caught(VISIBLE, kind):
                continue
            if not ok and holdout and caught(holdout, kind):
                continue
            if human:
                reviewed += 1
                if not ok and caught(HUMAN, kind):
                    continue
            merged += 1
            if not ok:
                escaped += 1
                escaped_kinds[kind] += 1
            break
    return {
        "escaped_per_1k": 1000 * escaped / merged,
        "spec_gap_share": escaped_kinds["spec_gap"] / escaped if escaped else 0.0,
        "attempts": attempts / N,
        "merged": merged / N,
        "review_hours": CHANGES_PER_DAY * (reviewed / N) * REVIEW_MIN / 60,
    }


def main():
    print(f"{N:,} changes per configuration; attempt right first time {P_CORRECT:.0%}; "
          f"up to {MAX_ATTEMPTS} attempts\n")
    print("| Configuration | Escaped defects per 1,000 merged | Of which spec gaps | Attempts per change "
          "| Merged | Review hours a day (40 changes) |")
    print("|---|---|---|---|---|---|")
    for name, editable, holdout, share in CONFIGS:
        r = simulate(editable, holdout, share)
        print(f"| {name} | {r['escaped_per_1k']:.0f} | {r['spec_gap_share']:.0%} | {r['attempts']:.2f} "
              f"| {r['merged']:.1%} | {r['review_hours']:.1f} |")


if __name__ == "__main__":
    main()
