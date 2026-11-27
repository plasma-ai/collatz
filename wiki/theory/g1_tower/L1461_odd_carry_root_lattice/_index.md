---
name: theory/g1_tower/L1461_odd_carry_root_lattice
desc: |
  Primitive carry gcds determine an exact odd congruence lattice. Large gains
  can force its shortest direction to vanish at the retained integer bank.
tags: []
sources: []
id: L1461
statement: |
  For a positive grouped reset sum with at least one carry-only group,
  write its bank group y_*=A M+B, A=3^D, and put
  I=gcd(out(y_G):G is carry-only), R=-B*A^(-1) mod I, using R=0 if I=1.
  Its common outside-{2,3} divisor is g=gcd(I,M-R). The lattice
  Lambda={(U,V) in Z^2:UR+V=0 mod I} has index I, evaluation image
  ev_M(Lambda)=g Z, and kernel (I/g) Z(1,-M).
  For any positive integer M, any I>=1 and residue R, put c=M^2+1.
  If g^2>c I, its Euclidean successive minima satisfy
  lambda_1=(I/g)sqrt(c) and
  g/sqrt(c)<=lambda_2<=sqrt(g^2/c+I^2*c/(4g^2)).
  Every nonzero-evaluating form, including every nonzero same-sign form,
  has norm at least g/sqrt(c). If g^2>=M I, there is a nonnegative form
  of norm at most g and value g; when its first coordinate is nonzero,
  its modulus seed bound is exactly M. Intersections for coprime moduli
  preserve the same root line and multiply I, g, and I/g separately.
  On the g=1 face a two-group partition whose bank group contains the
  final carry and whose primitive budget is <=K necessarily has
  g^2/I >= M*3^D/2^K. Thus on a nondecreasing unbounded bounded-increment
  tape, with fixed M, every such useful partition eventually has the
  admissible integer-root direction as its shortest direction.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L1459]
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1461_odd_carry_root_lattice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1461_odd_carry_root_lattice/_proof|_proof]]: An exact evaluation ideal yields kernel and successive-minimum formulas;
fixed-integer CRT accumulation does not create independent root directions.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
derives the image, kernel and norm bounds and gives a same-integer
two-prefix CRT witness. No independent review or Lean warrant is asserted.

**Dependency role.**
[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459 supplies the
exact primitive budget used in the late-bank corollary]]. This odd
congruence lattice is not identified with
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455's dyadic
carry-image lattice]]; the latter is a different construction with a
related admissible-root obstruction.

The [[theory/g1_tower/L1459_primitive_grouped_budget/evidence/_index|shared
exact evidence]] checks all formulas, the actual bank-1 prefix and its next
reset, and the cyclic controls. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|whole-target
argument]] still needs H1 arithmetic controlling more than determinants,
signs or CRT intersections.

## Roadmap

The lattice theorem is closed at author standing. The remaining
nonvanishing or second-direction supplier is not proved by this theorem.
