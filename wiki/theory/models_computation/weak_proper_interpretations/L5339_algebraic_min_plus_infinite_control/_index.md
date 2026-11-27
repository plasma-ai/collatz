---
name: theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control
desc: "A complete algebraic min-plus pair is uniformly proper with infinitely many normalized states but fails canonical weakness."
tags: []
sources: []
id: L5339
statement: |
  With min-plus arithmetic, alpha=beta=(0,0), F=3+((0,2),(3,1)) and T=3+((0,2),(2-sqrt(2),-sqrt(2))) (3 added to every entry), every edge has weight at least 3-sqrt(2)>1, so the canonical value is uniformly proper. Its set of row states normalized by subtracting the minimum coordinate is infinite. The row-difference update is clip(delta+t,[-2,2]) for t=1 or -sqrt(2); the feedback choice t=1 when delta<=0 and t=-sqrt(2) otherwise stays unclipped and gives pairwise distinct differences. The value fails weakness at 3->5 with values 3-sqrt(2) and 7-sqrt(2).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:33:55Z
---

# theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_proof|_proof]]: Author proof with exact hypotheses, integral comparisons, and stated limits.

[[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence/_index|evidence/]]: Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument.

***

## Meaning of the counterexample

Compact normalized state space is insufficient for finite control with
real algebraic weights. This exact two-state system makes that distinction
while retaining uniform properness. Its explicit odd-step failure means
it is not a Collatz certificate and supplies no conclusion about orbits.
The infinite-state assertion is proved symbolically; the finite test uses
only exact arithmetic in Q(sqrt(2)).


## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent
whole-statement examination. Its finite evidence tests the explicitly
described identities and examples; it does not verify the asymptotic proof.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence/main.py`.
The checker also works under `python -O` and resolves inputs relative to
its own file. It uses no solver or cached success record.

## Roadmap

The stated result has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/_index|boundedness construction]] remains open.
