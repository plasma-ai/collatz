---
name: theory/g1_tower/L3699_proportional_gap_quotient_covolume
desc: A subquadratic residual source index proves the macroscopic rank-55 quotient covolume bound.
tags: []
sources: []
id: L3699
statement: "For a=3, m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1 and integers h>=12, let Q_h be the exact rank-55 source quotient with the input-induced Euclidean metric and bit-length weights of L3695. Then log2 covol(Q_h)<=(53/3)log2(3) h^2+o(h^2), which is strictly below (88/3)h^2+o(h^2). More generally, for a=3 or 5, the residual index R_h of the actual asymmetric source image over its common three-source basis away from 2a, defined in the proof, has log2 R_h=o(h^2). This asymptotic conclusion uses the fixed-base Bugeaud-Corvaja-Zannier power-gcd theorem; it supplies no last-successive-minimum bound or fixed-tape exclusion."
status: proved
tier: 0
depends_on:
- L3693
- L3695
created: 2026-10-28T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3699_proportional_gap_quotient_covolume

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_proof|_proof]]: The exact source index and a weighted block minor imply the covolume upper bound.

[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/residual_index|residual_index]]: A linear-factor annihilator and collision removal bound the actual residual module at all prime powers.

[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/source_determinants|source_determinants]]: Exact finite source determinants, left extensions and local unit identities.

***

**Standing.** Proved at author standing, tier 0, relative to the exact external
power-gcd premise stated below. No independent examination or Lean proof is
claimed. The fixed proportional-gap tape remains open.

The [proof](_proof.md) combines an exact weighted Gram minor with the
actual image index. The [source determinant identities](source_determinants.md)
factor the finite quantities, and the [residual-module proof](residual_index.md)
bounds all prime-power multiplicities. A fixed-prime estimate also pays the
entire omitted seven-primary index without asserting equality of selected
minor ideals.

**Dependency roles.**
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safely scaled asymmetric sources and their valuation and ordinary-height bounds]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the exact integral quotient, its metric and the conditional integer consumer]].
The present residual module is different from L3680's source ideal; its
local estimate is proved here, not transferred from that ideal.

## External premise

For fixed multiplicatively independent integers A,B>=2 and every epsilon>0,
gcd(A^n-1,B^n-1)<exp(epsilon n) for all sufficiently large n. The threshold
is ineffective. This is the
[[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|Bugeaud-Corvaja-Zannier fixed-base theorem]],
used only with (A,B)=(a^3,8), a=3 or 5. The linked library card distinguishes
the author copy it records reading, its source-statement review, and the author
reconstruction of the proof.
[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_proof|L3680's proof retains that author reconstruction, relative to the rational Subspace Theorem; no L3680 result is consumed]].
No growing-base or growing-dimension version is imported.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covolume-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page specifies the finite domains, exact arithmetic and limitations]].
The tests reconstruct determinant identities, annihilators, collision-removal
identities, local indices and actual image HNFs. The asymptotic conclusion
follows from the argument and its explicit external premise, not a table.

## Remaining link

[[theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound/_index|Q55 remains open]].
The covolume bound plus a subquadratic excess of the last minimum over the
mean logarithmic covolume length would suffice; that shape estimate is
unproved. This is a sufficient decomposition, not an equivalence.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes|The three-mode continuation keeps the integral dual condition and its exact remaining gap]].

## Roadmap

The stated rank-55 quotient covolume bound is closed at author standing (tier 0, relative to the Bugeaud–Corvaja–Zannier fixed-base gcd theorem; no independent review or Lean formalization). Proving the shape estimate linking covolume to [[theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound/_index|the open macroscopic quotient bound Q55]] in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes|the three-mode continuation]] remains open.
