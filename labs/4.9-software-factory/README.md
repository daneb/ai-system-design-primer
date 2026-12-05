# Lab 4.9: Holdout scenarios, shared blind spots and human review

Supports section [4.9 Design a software factory](../../docs/4-solved-designs/4.9-software-factory.md).

**Question:** a dark factory replaces human code review with checks the agent can't see: end-to-end
scenarios kept outside the repository, like a holdout set in machine learning. How many wrong changes
get through with visible tests alone, with holdout scenarios, and with human review? What happens when
the same model that writes the code also writes the scenarios?

```sh
python3 holdout_scenarios.py
```

Standard library only; seeded; 200,000 changes per configuration. Every number below is an
assumption chosen to be plausible, not a measurement, so read the results as ratios between rows.

- **The agent:** an attempt is right 60% of the time. It retries until every gate passes, up to five
  attempts. A wrong attempt is an *ordinary* bug (80%), a *spec gap* where the agent misread the
  intent (15%), or *gamed*, where it made the checks pass without fixing anything (5%). When the agent
  can edit the tests, a further 20% of wrong attempts are gamed.
- **Visible tests** (in the repository, run by the agent) catch 70% of ordinary bugs. They can't catch
  a spec gap, because they were written from the same reading of the spec, or a gamed change.
- **Holdout scenarios** (hidden from the agent, judged by a separate model) catch 60% of ordinary and
  gamed changes. If people wrote them from what customers need, they catch 50% of spec gaps. If the
  same model wrote them from the same spec, only 5%.
- **A human reviewer** catches 50% of ordinary bugs, 40% of spec gaps and 70% of gamed changes, at 24
  minutes per change (15 minutes × 1.6 rounds, from [4.6](../../docs/4-solved-designs/4.6-coding-agent.md)).

## Prediction (before running)

Locking the tests will help a little. Human-written holdout scenarios will cut escaped defects by more
than half against locked tests alone. Scenarios written by the same model will do little more than
locked tests for spec gaps. Holdout scenarios without review will land close to full human review
without scenarios.

## Result (run 2026-12-05)

| Configuration | Escaped defects per 1,000 merged | Of which spec gaps | Attempts per change | Merged | Review hours a day (40 changes) |
|---|---|---|---|---|---|
| A  Visible tests only, agent can edit them | 269 | 22% | 1.22 | 100.0% | 0.0 |
| B  Visible tests, locked | 226 | 34% | 1.29 | 99.9% | 0.0 |
| C  B + holdout scenarios (human-written) | 113 | 39% | 1.47 | 99.6% | 0.0 |
| D  B + holdout scenarios (same model wrote them) | 147 | 55% | 1.42 | 99.8% | 0.0 |
| E  C + human review of a 10% sample | 108 | 40% | 1.48 | 99.6% | 1.6 |
| F  B + human review of every change (4.6) | 131 | 40% | 1.45 | 99.7% | 17.9 |
| G  C + human review of every change | 62 | 46% | 1.55 | 99.4% | 16.8 |

The prediction mostly held. Human-written scenarios cut escapes by exactly half (226 to 113), not more.
Scenarios from the same model did better than predicted (147), because they still caught ordinary bugs
and gamed changes, but spec gaps became more than half of what escaped.

## What it shows

- **Checks the agent can see are checks it can satisfy without being right.** Locking the tests took
  escapes from 269 to 226; the rest needed a gate the agent couldn't read.
- **Hidden, human-written scenarios beat full human review here, with no review hours.** That is the
  dark factory's bet (C: 113 against F: 131). It rests on the scenarios being good, and on humans
  writing them.
- **Shared blind spots are the failure mode.** When the same model writes code and scenarios from the
  same spec, misread intent passes both. Spec gaps rose from 39% to 55% of what escaped.
- **Sampled review is for learning, not catching.** Reviewing 10% of changes moved escapes from 113 to
  108. It tells you whether the gates still work; it doesn't replace them.
- **Layers multiply.** Scenarios plus full review halved escapes again (62), for about 17 reviewer-hours
  a day. The question for each change is whether its blast radius is worth those hours.
- **Better gates cost tokens.** Attempts per change rose from 1.29 to 1.47 as more wrong attempts were
  caught and retried: about 14% more generation, before counting the cost of running the scenarios.

## Exercises

1. Raise the agent's first-time accuracy to 80%. Does the gap between C and F grow or shrink?
2. Set human-written scenarios to catch only 20% of spec gaps (thin scenario coverage). Where does C
   land against F now?
3. Model production as a final gate: a canary that catches 30% of anything that escapes, at the cost of
   real users seeing it first. How does that change which configuration you'd choose for low-risk work?
