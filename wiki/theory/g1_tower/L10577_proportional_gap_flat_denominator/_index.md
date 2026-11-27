---
name: theory/g1_tower/L10577_proportional_gap_flat_denominator
desc: "An exact odd denominator obstructs a globally constant scalar output at subquadratic integral input price."
tags: []
sources: []
id: L10577
statement: "For the direct proportional-gap sources at a in {3,5} and eta=+/-1, h>=6, m=floor(18h/5), D=floor(h/6), let N=2a^Emax and kappa=binomial(m+h+1,2)-h(h+1)-(D+1)^2. If integer inputs satisfy the five descent equations and F0=C+u^g T with nonzero integer C, then a^max(0,k+11n+10-Emax) divides C whenever n>=2 and k=binomial(n,2)<min(g,kappa). For globally constant F0 this forces log2|C| >= (127/72)log2(a)h^2+O(h), hence excludes such a supplier with total input coefficient log-height o(h^2), at every input degree. The finite-gap choice g=h^2 is not excluded."
status: proved
tier: 0
depends_on:
- L10563
- L10572
- L10574
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T20:49:48Z
---

# theory/g1_tower/L10577_proportional_gap_flat_denominator

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10577_proportional_gap_flat_denominator/_proof|_proof]]: An exact odd denominator obstructs a globally constant scalar output at subquadratic integral input price.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
review, proof of the fixed-tape exclusion, or strict-keystone classification
is asserted. The finite clauses have only their stated domains.

[[theory/g1_tower/L10577_proportional_gap_flat_denominator/_proof|The proof]] gives the complete argument, dependency roles,
controls and limits.

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --integral-selection-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the exact
inputs, reconstruction, arithmetic and selectable finite parts. The full
check takes about five to eight minutes and does not test a cofinal height theorem.

## Roadmap

The stated auxiliary result is complete at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] keeps the
nonzero-constant coefficient-height supplier open and states the tested
coordinate continuation.
