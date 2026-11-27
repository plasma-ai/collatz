---
name: theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound
desc: "Open cofinal last-minimum estimate for the exact rank-55 source quotient on the macroscopic window sequence."
tags: []
sources: []
id: L3697
statement: "For a=3, eta=1, m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1 and h tending through integers h>=6, let Q_h be the rank-55 quotient of the safely scaled integral three-source forms, with the input-induced Euclidean quotient metric and exact bit-length weights defined in L3695. Then log2 lambda55(Q_h)<= (8/15+o(1))h^2. This is an open sufficient supplier for excluding the one proportional-gap tape; no claim of strict weakness relative to that exclusion is made."
status: open
depends_on:
- L3695
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T17:15:48Z
---

# theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound

[[theory/g1_tower/_index|..]]

***

**Standing.** Open; no verification tier.

**Dependency roles.** [[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695]] defines the exact lattice and metric and proves the conditional fixed-tape consequence; it supplies no proof of the estimate.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The exact finite checks reconstruct identities, integer inputs and counterexamples. They do not prove a cofinal norm estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The editable sketch isolates Q55, global source-chart gluing, the failed minor shortcuts, and the remaining ordinary norm bound]].


[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 proves the sufficient covolume bound at author standing]].
It leaves the last-minimum estimate above open. A subquadratic excess over
the mean logarithmic covolume length would suffice, but is not necessary
for Q55 and has not been proved.

[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|The pure-A dual estimate is closed with its fixed-base gcd premise]].
[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_index|The coupled case retains an exact arithmetic A-lift coset]].
Allowing an arbitrary real A lift fails even on the complete projected B
lattice. The uniform coset-distance estimate remains open; finite
certificates for specified pairs do not settle it.
[[theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_index|Individual finite-theta source directions span the quotient but cost too much at a=3]].
That barrier leaves combinations outside the exact Taylor-line condition
and other auxiliary constructions open.
