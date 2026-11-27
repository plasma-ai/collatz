---
name: theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier
desc: "Sublinear window spread cannot pay the safe full-spanning-set certificate; primitive field content retains an explicit lcm obligation."
tags: []
sources: []
id: L3694
statement: "Assume the rational finite-place Subspace Theorem used in L3680. For a=3, m/h tending to a finite c>=2 and asymmetric spread D=o(h), the safe weighted descent lattice Y of k>=3 distinct windows satisfies log2 lambda_(20k-5)(Y,W)>=b(c)h^2+o(h^2), b(c)=log2(3)(2c-1)/11. Its uniform field-value/triangle-height certificate has rate at most Delta(c,0)-b(c)<0, with Delta defined in the proof. For primitive field forms with individual coordinate contents g_delta, G_h=lcm g_delta and g_*=max g_delta, the lower bound is b(c)h^2+log2 g_*-log2 G_h+o(h^2), and that certificate is at most (Delta(c,0)-b(c))h^2+log2 G_h+o(h^2). Thus this primitive certificate requires a quadratic lcm-content contribution. No subquadratic bound on G_h, bound on actual selected output margins, or macroscopic-spread obstruction is asserted."
status: proved
tier: 0
depends_on:
- L3679
- L3680
- L3693
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:44:05Z
---

# theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_proof|_proof]]: Sublinear window spread cannot pay the safe full-spanning-set certificate; primitive field content retains an explicit lcm obligation. Proof.

***

**Standing.** Author-recorded, tier 0; no independent verification.

[[theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_proof|Proof, exact hypotheses and scope]].

**Dependency roles.** [[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_index|L3679]] supplies local moment multiplicities, [[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680]] the fixed-base power-gcd summation relative to the stated Subspace Theorem, and [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]] the asymmetric values and source-normal-form map.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The exact finite checks reconstruct identities, integer inputs and counterexamples. They do not prove a cofinal norm estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The editable sketch isolates Q55, global source-chart gluing, the failed minor shortcuts, and the remaining ordinary norm bound]].
