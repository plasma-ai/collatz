---
name: theory/g0_cycles/L1149_bounded_path_collision_bound
desc: "The uniform collision certificate fails even for positive integer paths confined to their full numerator height window."
tags: []
sources: []
id: L1149
statement: |
  For every N,K with N>=3, K>=1, 2^N>3^K and N<2K, put
  B=floor(2^(N-K)(3^K-2^K)/(2^N-3^K))+1. Let S consist
  of positive integers a<B whose first N iterates have K odd
  steps and all N+1 states in [1,B). For each integer d put
  h(d)=#{a in S:T^N(a)-a=d}. Then
  sum_d h(d)(h(d)-1)<N(N-1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1149_bounded_path_collision_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1149_bounded_path_collision_bound/_refutation|_refutation]]: The uniform collision certificate fails even for positive integer paths confined to their full numerator height window.

[[theory/g0_cycles/L1149_bounded_path_collision_bound/evidence/_index|evidence/]]: Exact executable checks for L1149, with finite coverage and limitations.

***

**Standing.** Author-recorded refutation, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_refutation.md](_refutation.md).



## Evidence

The checker reads the retained 1198-start witness, replays every path and affine numerator, checks disjointness, domain, weights, denominators and the exact ordered-collision count. It uses integers only and normally takes under a second. No search completeness is asserted.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1149_bounded_path_collision_bound/evidence/main.py
```

## Roadmap

The proposition's refutation is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
