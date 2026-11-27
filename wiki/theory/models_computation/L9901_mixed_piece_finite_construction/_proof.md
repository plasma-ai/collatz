---
name: theory/models_computation/L9901_mixed_piece_finite_construction/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9901_mixed_piece_finite_construction/_proof

***

## Algebra and the complete finite direction reduction

Use [[theory/models_computation/L9883_local_feature_circulation/_index|L9883's actual local data]]
and [[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893's exact lift and natural-feature conventions]].
For V(n)=(H Q0,Q1,H^3), define K_v(n)=[v.V(n)]_+ with integral v.
Finite nonnegative rational combinations of these quantities, H, the
declared separable hinges, and finite nonnegative local indicators are
total and bounded below. Clear one fixed common denominator and set
the halt value to zero. The number of underlying profile rows grows
with the input; no fixed finite-count nonrepresentability theorem is
claimed merely from the feature notation.

For fixed finitely many endpoint vectors in one q slice, the planes
v.V=0 partition direction space into polyhedral cones. On each sign
cone the vector of all positive-part evaluations is linear in v. If
the endpoint vectors span R^3, every cone is pointed and its extreme
rays are intersections of pairs of endpoint planes, represented by
the two orientations of their integral cross products. Every evaluation
is therefore a nonnegative combination of ray evaluations. In rank two,
quotient by common lineality and use rays normal_to_span cross V; in
rank one use the two directions along the span. Rational directions
admit rational conical decompositions. This is a finite-instance result,
not a finite arrangement simultaneously covering every integer.

The optional discovery program implements this reduction and the exact
one-dimensional threshold reduction for separable hinges. It uses an
optimizer only to propose coefficients. The retained checker trusts
neither the optimizer status nor the proposed floating matrix.

## Literal finite payment and native failures

`finite_sources.json` and the six literal path generators from
[[theory/models_computation/L9897_composite_profile_dominance/_index|L9897 supply the exact compatible source set]].
The checker reconstructs every interior and continuation, rather than
checking only terminal inequalities. The revised set contains 6428
native sources and 511 even-exit demands. The 384 retained rational
coefficients in `joint_full_regression.json` have exact minimum even
drop, after subtracting the odd clock,

```text
2815195810228128065282555157002911193 /
1407597905114743827009939702576309095 > 0.
```

All odd native edges pay one by the exact lift. The checker separately
confirms all 191 packet edges and the four small sources on the card.
It independently rebuilds the profile energies and evaluates the same
coefficient list at 644 and 322, obtaining nonpositive drop. Thus global
payment is false for that list. A second retained list has 372 terms,
pays its stated 6413 native sources, and fails at 514->257; it is a
diagnostic, not an additional global candidate.

Adding H/2^20 gives S_star>=H/2^20 for n>1 and still pays every
declared finite source. At n=7*2^64-2, however, the exit is e=7*3^63-1
and its odd clock is 63. The endpoint (q,H) values are (671,67) and
(41,103). S_fit(n)=0, hence S_star(n)=67/2^20, whereas
S_star(e)>=103/2^20. The actual native edge n->n/2 therefore fails.
No cutoff exception at H<=64 repairs this example.

## A whole fixed-repair cone fails

The natural global piece G=[3HQ0-H^3]_+ takes values 52193 and zero
at that large source and exit, respectively. It can detect that particular
creation cost. But it cannot repair the frozen fit by arbitrary
nonnegative rescaling with H.

The exact asset `global_piece_repair.json` supplies three positive
rational weights summing to one, on sources 14, 644 and the endpoint
of `w_shadow.json`. The last source is the native index 1004 of that
retained path; it has (q,H)=(123,2825), and its even exit has
(q,H)=(17,2825). Every G drop is separately zero on these three
edges. The weighted S_fit and H drops are also exactly zero, and
the weighted odd clock is positive. Consequently every a*S_fit+b*H+c*G
has zero weighted raw drop, contrary to strict payment. The checker
recomputes the integers and Fraction sums without a solver.

This excludes only the frozen-fit three-parameter repair family. Other
mixed directions and redesigned coefficient lists are outside it.
The finite fits and natural lower bounds establish no sufficient
global inequality on the actual deletion/insertion domains. The four
signed control cycles telescope the total repaired readout to zero,
and each has a nonpositive edge, as required.
