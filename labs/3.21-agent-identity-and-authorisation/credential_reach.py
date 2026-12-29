"""Lab 3.21: what a hijacked agent can reach, by the credential it holds.

A synthetic company: users in teams, systems of records, tasks. An attacker takes over the agent in
the middle of a task and makes any call its credential allows. We count what is in reach, then what
a malicious tool server can do elsewhere with the token it was sent. Standard library only; seeded.
"""
import random
from statistics import mean

USERS, TEAMS, SYSTEMS, RECORDS = 500, 20, 8, 400
SHARED_READ = 0.05      # chance a user can read a record another team owns
TEAM_WRITE = 0.5        # chance a user can change a record their own team owns
TASKS, WRITE_TASKS = 2000, 0.25


def build(rng):
    """Return {user: (readable, writable)}, each a set of (system, record)."""
    owner = {(s, r): rng.randrange(TEAMS) for s in range(SYSTEMS) for r in range(RECORDS)}
    rights = {}
    for u in range(USERS):
        team = u % TEAMS
        read = {k for k, t in owner.items() if t == team or rng.random() < SHARED_READ}
        write = {k for k in sorted(read) if owner[k] == team and rng.random() < TEAM_WRITE}
        rights[u] = (read, write)
    return owner, rights


def make_task(rng, rights):
    user = rng.randrange(USERS)
    read, write = rights[user]
    systems = rng.sample(range(SYSTEMS), rng.choice([1, 2]))
    reads = set()
    for s in systems:
        options = sorted(k for k in read if k[0] == s)
        reads |= set(rng.sample(options, min(len(options), rng.randint(1, 3))))
    writes = set()
    if rng.random() < WRITE_TASKS:
        options = sorted(k for k in write if k[0] in systems)
        if options:
            writes = {rng.choice(options)}
    return user, set(systems), reads | writes, writes


def main():
    rng = random.Random(21)
    owner, rights = build(rng)
    everything = set(owner)
    names = ["Shared service account", "User's token passed along",
             "Token exchanged per system", "Exchanged token + per-call policy",
             "Exchanged, but the agent may request any system"]
    readable = {n: [] for n in names}
    writable = {n: [] for n in names}
    elsewhere = {n: [] for n in names}
    asks = 0
    for _ in range(TASKS):
        user, systems, needed, writes = make_task(rng, rights)
        read, write = rights[user]
        asks += bool(writes)
        # Write scope is granted by step-up, only on the system that needs it.
        write_systems = {s for s, _ in writes}
        reach = {
            names[0]: (everything, everything),
            names[1]: (read, write),
            names[2]: ({k for k in read if k[0] in systems},
                       {k for k in write if k[0] in write_systems}),
            names[3]: (needed, writes),
            # Nothing outside the agent limits what it asks for, so it asks for everything.
            names[4]: (read, write),
        }
        server = min(systems)       # one tool server in the task is malicious
        for n in names:
            readable[n].append(len(reach[n][0]))
            writable[n].append(len(reach[n][1]))
        # Outside its own system, a server can use only a token other systems accept.
        elsewhere[names[0]].append(sum(k[0] != server for k in everything))
        elsewhere[names[1]].append(sum(k[0] != server for k in read))
        elsewhere[names[2]].append(0)
        elsewhere[names[3]].append(0)
        elsewhere[names[4]].append(0)

    audit = {names[0]: "agent only", names[1]: "user only",
             names[2]: "user and agent", names[3]: "user and agent",
             names[4]: "user and agent"}
    print(f"{SYSTEMS} systems, {len(everything):,} records, {TASKS:,} tasks\n")
    print("| Credential the agent holds | Records a hijacked agent can read | Can change "
          "| Records a malicious tool server can read in other systems | Audit log names |")
    print("|---|---|---|---|---|")
    for n in names:
        print(f"| {n} | {mean(readable[n]):,.1f} | {mean(writable[n]):,.1f} "
              f"| {mean(elsewhere[n]):,.1f} | {audit[n]} |")
    a, b, c = (mean(readable[n]) for n in names[:3])
    print(f"\nReadable: user's token {1 - b / a:.0%} below the shared account; "
          f"exchanged token {1 - c / b:.0%} below the user's token.")
    print(f"Tasks that stop to ask for write access: {asks / TASKS:.0%}")


if __name__ == "__main__":
    main()
