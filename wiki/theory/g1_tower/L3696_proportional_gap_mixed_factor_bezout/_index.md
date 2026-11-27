---
name: theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout
desc: "Adjacent and next-nearest mixed factors admit uniform scalar-seven Bezout identities with complete linear coefficient height."
tags: []
sources: []
id: L3696
statement: "Let F=Q(t), t^20=2, O=Z[t], a>=3 odd, q=t^26/a, beta=a/2 and F_n=1-beta q^n. For every integer n, each ideal (F_n,F_(n+1)) and (F_n,F_(n+2)) in O[1/(2a)] contains the scalar7. The proof gives explicit Laurent-polynomial Bezout coefficients of logarithmic rational-coordinate numerator and denominator height O_a(|n|+1), using only primes dividing2a before the fixed inverse denominator7. In particular the two ideals become unit ideals after inverting7. This local assertion does not identify any global maximal-minor ideal or bound the rank-55 quotient minimum."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:44:05Z
---

# theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_proof|_proof]]: Adjacent and next-nearest mixed factors admit uniform scalar-seven Bezout identities with complete linear coefficient height. Proof.

***

**Standing.** Author-recorded, tier 0; no independent verification.

[[theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_proof|Proof, exact hypotheses and scope]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The exact finite checks reconstruct identities, integer inputs and counterexamples. They do not prove a cofinal norm estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The editable sketch isolates Q55, global source-chart gluing, the failed minor shortcuts, and the remaining ordinary norm bound]].
