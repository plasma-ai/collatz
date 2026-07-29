---
name: spine_potential/L529_no_divergent_orbit/routes/three_cell_partition/evidence
desc: |
  Machine evidence for the three-cell partition route: the literal
  cells partition the label states allowed by BoundedDepth => H2 (the
  forbidden bounded-H1 state exhibited as the one double-count),
  bounded depth forces a bounded-depth pd subsequence on every finite
  test orbit, a depth-bounded orbit admits no depths-to-infinity pd
  stream, and both displayed equivalences hold exhaustively over the
  Boolean cell states, mutation controls convicted.
tags: []
sources: []
created: 2026-07-29T14:07:32Z
updated: 2026-07-29T14:58:03Z
---

# spine_potential/L529_no_divergent_orbit/routes/three_cell_partition/evidence

[[spine_potential/L529_no_divergent_orbit/routes/three_cell_partition/_index|..]]

[[spine_potential/L529_no_divergent_orbit/routes/three_cell_partition/evidence/main.py|main.py]]: four checks, no arguments, stdlib only, exact `int` arithmetic
throughout — no floating point anywhere, so every reported equality and
inequality is exact. Seeds `1..2000`, long window 256 `T`-steps, `K`-range 128.

***

1. **Cover and disjointness.** Exactly one of the route's literal cells holds
   on each of the three `(BoundedDepth, H2)` states allowed by (2)
   `BoundedDepth => H2`, and on the one forbidden state — bounded depth with
   H1 — the literal triple double-counts (a)+(c): disjointness of (a) and (c)
   is exactly what (2)/(3) buy, so the cover is a partition modulo the kernel
   lemma, not by label bookkeeping. All 2,000 finite test orbits are
   depth-bounded and hence land in cell (a).
2. **`BoundedDepth => H2`.** For every seed and every `K < 128`, a pd time
   `k >= K` exists and its checkpoint depth is at most the orbit's own depth
   bound — 256,000 `(seed, K)` instances over 267,171 pd times seen. `D3` is
   computed exactly: past the first repeat every term of `3 v2(T^k(x)+1) - 2k`
   drops by `2L`, so the maximum is attained inside the preperiod-plus-cycle
   prefix and the domain is exhaustive, not truncated. The mutation "every time
   is pd" — which would make the check vacuous bookkeeping rather than a use of
   pd recurrence — is convicted at seed 1, time 1.
3. **A depth-bounded orbit has no depths-to-infinity pd stream.** No pd depth
   exceeds the orbit-wide bound on any of the 2,000 orbits, so H1 fails at
   `V = D` wherever the depth is bounded. The mutation claiming the bound is the
   *seed's* depth rather than the orbit's is convicted at seed 2.
4. **The two equivalences.** `L528 <=> kill(a) and kill(b)` and
   `L529 <=> kill(a) and kill(b) and kill(c)` on all 36 two-point models
   respecting `BoundedDepth => H2`. The mutation dropping that constraint is
   convicted on 11 models, and the script asserts that **every** breaking model
   contains a bounded-depth H1 point — the exact configuration the kernel lemma
   excludes. This is what pins where the equivalences' weight sits: the
   right-to-left directions are cover logic, and the one consuming direction is
   the L528 equivalence's left-to-right, which consumes (2); the L529
   equivalence consumes neither redundancy fact, and every breaking model
   breaks the L528 form.

**What the evidence does not do.** No finite run exhibits a divergent orbit, so
nothing here supports any asymptotic claim: checks 1 and 4 are propositional, and
checks 2 and 3 exercise the two non-immediate ingredients — pd recurrence and the
orbit-wide depth bound — on exactly the finite orbits where they are decidable.
The route's statements (1)–(4) are carried by its kernel check against the L527
and L528 shells, not by this run.
