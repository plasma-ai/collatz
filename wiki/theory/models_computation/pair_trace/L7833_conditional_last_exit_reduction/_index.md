---
name: theory/models_computation/pair_trace/L7833_conditional_last_exit_reduction
desc: "An explicitly assumed integer ancestor thickness plus a smaller escape count rules out divergence; last exits retain the thick atom."
tags: []
sources: []
id: L7833
statement: |
  Fix 0<gamma<=1. Assume every divergent orbit contains an actual
  integer a whose ancestor count in [1,N] is at least c_a N^gamma
  for all sufficiently large N, with c_a>0. If for some A>max(1,2-gamma),
  A<=2, gamma'<gamma, and C>0, the number P_N(A) of sources y<=N
  first exceeding N^A only after log2(N) steps is at most C N^gamma'
  for infinitely many dyadic N, then L529 holds.
  If the assumed ancestor bound instead counts paths confined to [1,N],
  one first-high-hit last-exit fiber has at least c_a N^gamma sources
  whenever a's orbit exceeds N^A. A smaller uniform fiber exponent
  at infinitely many scales is then another sufficient supplier.
  The thickness hypothesis is explicit and is not supplied here by
  an unqualified numerical or source-reading claim.
status: proved
tier: 0
depends_on: [L7831]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7833_conditional_last_exit_reduction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7833_conditional_last_exit_reduction/_proof|_proof]]: Complete argument and precise limits for L7833.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7831_finite_horizon_escape_count/_index|L7831 bounds the within-horizon part of the escape count]].

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
