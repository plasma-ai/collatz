---
name: theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation
desc: "The actual mixed graph has a full product congruence with paid grid factorials."
tags: []
sources: []
id: L10549
statement: "For the actual source rows of L3693 at integer h>=6, m=floor(18h/5), D=floor(h/6), a=3 or5, put r=h-D, R=O[1/(2a)], F_k=1-beta q^k. For 1-r<=k<=r, B1-c_k B0-U_k A belongs to F_k R, with the explicit theta-shift data in the proof. On any arithmetic subgrid K with positive integer step p and N>=1 points of this interval, the grid factorial D_K clears the interpolants C_K,U_K and D_K B1-D_K C_K(beta)B0-D_K U_K(beta)A belongs to (product_(k in K)F_k)R, including every prime-power multiplicity. The same identity holds for the compressed shift representatives. Its integral factorial numerator has ordinary logarithmic size alpha p N(N-1)/2+O(1) for p=1,2. This asserts no useful uniform height of an integral source lift."
status: proved
tier: 0
depends_on:
- L3693
- L3699
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:01:00Z
---

# theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_proof|_proof]]: Exact theta shifts give the mixed graph with its indispensable A correction.

[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/moment_boundary|moment_boundary]]: The first moment beyond the homogeneous range has an explicit nonzero boundary forcing.

[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/product_interpolation|product_interpolation]]: Gaussian-binomial clearing proves full product divisibility before specialization.

***

**Standing.** Author-recorded proof, tier0. The stated premises retain their
own standing. No independent examination, whole-tape proof or strict keystone
ruling is claimed.

The [proof](_proof.md) gives the argument and its exact scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact source polynomials, root strings and truncation cutoffs]].
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 supplies the common-root determinant and its mixed factors]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --mixed-gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page gives explicit finite subdomains, runtime and limitations]].
All-order bounds follow from the proof and its named premises, not finite tables.

## Roadmap

The auxiliary statement is proved at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform integral A-lift bound and Q55 as open]].
The fixed tape, the other X_c words, K_c and L527 remain open.
