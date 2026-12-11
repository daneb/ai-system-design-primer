# Lab 4.10: Which checks catch wrong SQL?

Supports section [4.10 Design a text-to-SQL analytics assistant](../../docs/4-solved-designs/4.10-text-to-sql-analytics.md).

**Question:** a model writes SQL for business questions. Running the query and retrying on errors
catches some mistakes, and voting over several candidates catches others. Which mistakes still get
through as confident wrong answers, and what does it take to stop them?

```sh
python3 sql_checks.py
```

Standard library only (`sqlite3`); seeded; runs in about a second. The model is simulated, but every
query runs for real against an in-memory sales database: 400 customers and 6,000 orders, with refunds
stored as negative amounts. There are 300 questions from four templates, such as "How many active
customers are in North?" and "Which region had the most revenue in March?" Each template has a correct
query and three wrong ones, and each sample the model writes is one of them:

- **Error:** an invented column or table, so the query fails.
- **Slip:** a random mistake that runs, such as a missing filter, an off-by-one date or the wrong sort
  order.
- **Misreading:** a consistent misunderstanding of a business term. "Active" is written as
  `status = 'Active'` when the data says `'A'`; "revenue" includes refunds; "orders" counts customers.

For a question the model understands, each sample is correct 70% of the time, a slip 15% and an error
15% (assumed). On 30% of questions (assumed) the model misreads a term. Then a sample is the misreading
55% of the time, correct 25%, a slip 10% and an error 10%. Supplying business definitions (a semantic
layer) cuts the misread questions from 30% to 5% (assumed).

An answer counts as correct when its result matches the correct query's result, whatever the SQL text.

## Prediction (before running)

One attempt: about 0.7 × 0.7 + 0.3 × 0.25 ≈ 57% correct, with about 15% failing outright. Retrying on
errors should turn most failures into answers, but the retries land in the same mix, so accuracy
should rise to about 65% and silent wrong answers rise too. Voting over five should fix most random
slips, because they disagree with each other. It should do nothing for misreadings, which agree with
each other, so I expect it to plateau around 70%. Definitions should matter more than either check,
lifting voting to about 90%.

## Result (run 2026-12-06)

![Line chart: share of questions answered correctly as the share of questions the model misreads rises from 0% to 50%. Voting over five candidates falls from 96% to 72%, retrying on errors from 80% to 64%, and one attempt from 72% to 57%.](result.svg)

With the model misreading a business term on 30% of questions:

| Strategy | Correct | Wrong, but returned confidently | No answer | Model calls per question | Of the wrong answers, from misreadings |
|---|---|---|---|---|---|
| One attempt | 63% | 24% | 13% | 1.0 | 51% |
| Retry on error (up to 3) | 72% | 28% | 0% | 1.2 | 44% |
| Vote over 5 | 81% | 19% | 0% | 5.0 | 81% |
| Retry + business definitions | 78% | 21% | 1% | 1.2 | 8% |
| Vote over 5 + business definitions | 94% | 6% | 0% | 5.0 | 28% |

As misreadings become more common:

| Questions misread | One attempt | Retry on error | Vote over 5 |
|---|---|---|---|
| 0% | 72% | 80% | 96% |
| 10% | 68% | 76% | 90% |
| 20% | 63% | 74% | 86% |
| 30% | 63% | 72% | 81% |
| 40% | 60% | 68% | 78% |
| 50% | 57% | 64% | 72% |

The direction held and the levels came out higher than predicted. On "which region had the most
revenue?", counting refunds never changed the winning region, so that misreading was harmless. Answers
are judged by result, not SQL text, so every row gained. Retrying did turn failures into answers, and
also raised confident wrong answers from 24% to 28%.

## What it shows

- **Retrying on errors trades "no answer" for "wrong answer".** Every failed query became an answer,
  and about a third of the recovered ones were wrong. An error is the safest failure there is, because
  it is visible.
- **Voting fixes slips, not misunderstandings.** With five candidates, 81% of the remaining wrong
  answers came from misreadings, because a model that misreads a term misreads it every time, and the
  wrong answer wins the vote.
- **Definitions beat more sampling.** Business definitions alone lifted a single retry from 72% to 78%.
  With voting they reached 94% and cut confident wrong answers from 19% to 6%.
- **Some wrong SQL is harmless.** Different queries can give the right answer, which is why evals should
  compare results, not SQL text.
- **So:** run queries and check them, but put the effort into definitions: a semantic layer, examples
  and clarifying questions. Show the SQL, because no automated check removes confident wrong answers.

## Exercises

1. Let a retry read the error message: make retries after an error 90% correct. How much does
   "Retry on error" gain, and does its share of confident wrong answers fall?
2. Add a check that flags a count of zero or a NULL sum for a person to look at. Which misreading does
   it catch, and what does it cost in false alarms?
3. Make slips vary between samples (several different wrong queries) instead of repeating. Predict
   what happens to voting before running.
