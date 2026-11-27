---
name: theory/g1_tower/L3695_proportional_gap_integral_source_quotient
desc: "The rank-55 source quotient retains the input metric and admits fully paid integer lifts; an explicit last-minimum bound would exclude the fixed tape."
tags: []
sources: []
id: L3695
statement: "For the safely scaled asymmetric source triples of L3693 at a=3 or5, consecutive windows with k>=4 give an integer descent lattice Y of rank20k-5 and a full three-source null lattice K of rank20k-60. The quotient Q=Y/K with the Euclidean input-weight quotient metric has dimension55 and Gram matrix R(Z^T W^-2 Z)^-1 R^T in the exact HNF coordinates defined in the proof. Given independent integer null vectors ell_i spanning K over R, every quotient vector of norm<=L has an integer lift of weighted infinity norm<=L+kappa, kappa=(1/2)sum_i||W ell_i||_infinity. The local relations give log2 kappa<=log2 Wmax+O(h+log h) for m=O(h). On m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1, a=3, the estimate lambda55(Q)<=2^((8/15+o(1))h^2) would give independent primitive original-bank outputs of margin greater than (41/9000+o(1))h^2 and exclude any positive integer realizing this one tape. The last-minimum estimate is not proved."
status: proved
tier: 0
depends_on:
- L3663
- L3667
- L3693
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:44:05Z
---

# theory/g1_tower/L3695_proportional_gap_integral_source_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_proof|_proof]]: The rank-55 source quotient retains the input metric and admits fully paid integer lifts; an explicit last-minimum bound would exclude the fixed tape. Proof.

***

**Standing.** Author-recorded, tier 0; no independent verification.

[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_proof|Proof, exact hypotheses and scope]].

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]] supplies the one original bank, [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]] the rational projection constraints, and [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]] the fully scaled finite forms, source rank and local relations.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The exact finite checks reconstruct identities, integer inputs and counterexamples. They do not prove a cofinal norm estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The editable sketch isolates Q55, global source-chart gluing, the failed minor shortcuts, and the remaining ordinary norm bound]].
