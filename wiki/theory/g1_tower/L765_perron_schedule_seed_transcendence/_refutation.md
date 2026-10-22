---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation
desc: |
  Failure of L765's supplied general analytic source inference.
  A common-scale family satisfies the printed near-unit hypotheses
  while escaping the coset and finite-ratio conclusions. The exact-unit
  L765 statement remains unresolved.
tags: []
sources: []
created: 2026-10-20T12:30:00Z
updated: 2026-10-20T12:59:25Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation

**Scope.** This is an argument-failure account by Plasma AI, not a
counterexample to [L765](_index.md). The original [_proof.md](_proof.md)
is retained. Its value-independence step invokes the general Theorem 1
of Corvaja–Zannier, *S-unit points on analytic hypersurfaces* (2005).
The family below defeats that printed formulation, its Lemma 3, and
the first conclusion of Proposition 3. It does not have exact units
for one fixed set of places, unlike the orbit used in L765.

## Exact common-scale family

For every integer m>=2, put A_m=2^(24m) and

```text
z_m = A_m (1,m,-m-1),        K=Q,        S={infinity,2},        v=2.
```

Use natural logarithms for heights. The three scalar heights are respectively
24m log(2), 24m log(2)+log m and 24m log(2)+log(m+1).
Their outside-S heights vanish because the coordinates are integers;
their inverse outside-S heights are
0, log oddpart(m) and log oddpart(m+1). The latter are
O(log m), hence little-o of the corresponding scalar heights.
The maximum local coordinate norm is exactly 2^(-24m), and the sum
of scalar heights is O(-log max_i |z_(m,i)|_2).

Common scaling cancels in projective height:

```text
h(z_m) = h(1:m:-m-1) = log(m+1).
```

The last equality uses the primitive integral coordinates, whose gcd
is one. This height tends to infinity; no little-o claim at a zero
or bounded denominator is used.

Every proper torus coset meets this sequence only finitely. Indeed a
nonzero integer character u=(u_1,u_2,u_3) evaluates to

```text
(-1)^u_3 2^(24m(u_1+u_2+u_3)) m^u_2 (m+1)^u_3.
```

If the exponent sum is nonzero, its absolute value tends to zero or
infinity and therefore takes any fixed nonzero value only finitely
often. If the exponent sum is zero, the remaining rational function
of m is nonconstant: constancy would force its orders at 0 and -1
to vanish, hence u_2=u_3=u_1=0. A nonconstant rational function has
finite fibers. A proper torus coset has a nontrivial constant
character, giving the assertion also on every infinite subsequence.

## Three printed conclusions fail

For Theorem 1 (printed page 78), take

```text
f(X_1,X_2,X_3) = (1+X_2+X_3)/(1-X_1).
```

This rational-coefficient power series converges near zero and is
defined at every z_m, with f(z_m)=1. Its scalar and outside-S
value-heights are zero, so the two value-height assumptions hold
as well as the coordinate assumptions just checked. A finite coset
cover of this sequence must include the whole torus. But f is not
polynomial there: its formal specialization X_2=X_3=0 is
1/(1-X_1). The specialization is a coefficient test, not an
asserted point of the torus.

For the first conclusion of Proposition 3 (printed pages 88–91),
use g=X_1+X_2+X_3. It vanishes at every z_m, so its local smallness
condition holds for every positive exponent. A finite collection of
proper cosets cannot cover the sequence, while g does not vanish
identically on the whole torus. No use of the additional uniformity
conclusion is necessary.

For Lemma 3 (printed pages 86–87), the three coordinates sum to
zero and every nonempty proper subsum is nonzero. Take the printed
small-height parameter d=1/24<1/12. Since 2^m>m+1 for m>=2,
the outside-S and inverse outside-S heights above satisfy the
required strict comparisons with d times each scalar height.
The pair ratios, up to reciprocals, are
1/m, -1/(m+1), and -m/(m+1). Each is injective, so no fixed finite
set can contain one of the pair ratios at every index.

The printed proof's projective-height comparison cannot control
these scalar heights after common S-unit scaling. The separate
reciprocal-constant issue on page 88 does not remove this family.
The [source interface](../../../research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit.md)
identifies the printed notation and exact application site.

## What survives and what remains open

As m varies, the coordinates acquire outside-S prime divisors.
Consequently this is not a disproof of an exact-unit theorem for one
fixed finite S, and it is not a counterexample to L765. The direct
recurrence, literal-seed, functional-independence, and DIV*/TENDING
arguments do not use this failed inference.

A replacement exact-unit implication can instead be posed using the
small-sum theorem at the chosen place and projective finiteness for
nondegenerate zero sums of exact units. Those are explicit arithmetic
obligations, not a repaired general source theorem supplied by this
account. L821's separate seed-transcendence proof through L823 also
does not establish independence of the two individual values with 1.
The complete L765 statement therefore remains open.
