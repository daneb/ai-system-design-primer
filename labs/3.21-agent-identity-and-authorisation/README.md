# Lab 3.21: What can a hijacked agent reach with each kind of credential?

Supports section [3.21 Agent identity and authorisation](../../docs/3-components/3.21-agent-identity-and-authorisation.md).

**Question:** an injected instruction takes over an agent in the middle of a task. How many records can
it read and change if the agent holds a shared service account, the user's own token, or a token
exchanged for this task? And how often does the narrower token interrupt honest work?

```sh
python3 credential_reach.py
```

Standard library only; seeded; runs in seconds. Everything is assumed: 500 users in 20 teams, and 8
systems of 400 records. A user can read their team's records plus about 5% of everyone else's, and can
change half of what their team owns. Each of 2,000 tasks touches one or two systems and one to three
records in each, and a quarter of tasks change a record. The attacker controls every tool call the
agent makes, but can't forge tokens.

## Prediction (before running)

The user's token will cut readable records by about 90% against the shared account. A token exchanged
per system will cut that by about 80% again, because a task touches one or two systems of eight. A
per-call policy will leave only the task's own records. About a quarter of tasks will stop to ask for
write access.

## Result (run 2026-12-29)

| Credential the agent holds | Records a hijacked agent can read | Can change | Records a malicious tool server can read in other systems | Audit log names |
|---|---|---|---|---|
| Shared service account | 3,200.0 | 3,200.0 | 2,800.0 | agent only |
| User's token passed along | 310.6 | 80.1 | 271.7 | user only |
| Token exchanged per system | 58.7 | 2.6 | 0.0 | user and agent |
| Exchanged token + per-call policy | 3.3 | 0.2 | 0.0 | user and agent |
| Exchanged, but the agent may request any system | 310.6 | 80.1 | 0.0 | user and agent |

Figures are averages per task. 25% of tasks stopped to ask for write access.

The prediction held: 90% below the shared account, then 81% below the user's token. That is no
surprise, since the assumed rights and task sizes nearly fix those numbers. The last row was added after the first
run, because the prediction had missed the case: the exchange protects nothing if a hijacked agent can
simply ask it for more tokens.

## What it shows

- **A shared account gives every user's data to whoever steers the agent.** The log can't say which
  user the agent was working for, either.
- **Passing the user's token along fixes the first problem and leaves the second.** Any tool server
  that receives it can replay it against the other systems, and the log can't tell agent from user.
- **Audience and policy stop different attackers.** The audience stops a malicious tool server. A
  policy at the gateway stops a hijacked agent, but not a server that already holds a usable token.
- **So:** decide which systems and scopes a task may use outside the agent, exchange for those only, and
  check each call. Expect to pay in prompts: here, one task in four.

## Exercises

1. Let every task touch four systems. How much of the exchanged token's advantage is left?
2. Grant write access up front instead of on request. What happens to "Can change", and is it worth
   the prompts saved?
3. Give the policy an error rate: 2% of calls it should block get through, and the attacker makes 200
   calls. How many records leak?
