---
name: theory/models_computation/L5822_ranked_inverse_budget/evidence
desc: Independent exhaustive words, complete smaller-orbit unions and guarded infinite-family samples test the finite query.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T10:00:36Z
---

# theory/models_computation/L5822_ranked_inverse_budget/evidence

[[theory/models_computation/L5822_ranked_inverse_budget/_index|..]]

[[theory/models_computation/L5822_ranked_inverse_budget/evidence/main.py|main.py]]: Exact independent enumeration, complete-union calibration, fixture replay and rank checks along growing tails.

***

Run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5822_ranked_inverse_budget/evidence/main.py
```

The entry point compares $6300$ finite budget queries with independent
word enumeration using the derived length bound. It checks complete-union
equivalence at $3341$ pairs, with thresholds through $13$ and states
through $256$, after certifying each smaller trajectory. It also checks
the required certificates, uniform odd-run samples through length $128$,
and ranked packet-tail replay. All arithmetic is exact, there are no
external inputs, and runtime is seconds. The general termination and
completeness statements are established in the written proof.

The complete union through $13$ also verifies that at threshold $14$
and query state $303$, the available $U$ branch can never capture, while
an explicit $P$ branch does. Thus the full branch recursion cannot be
replaced by priority for division by $3$.
