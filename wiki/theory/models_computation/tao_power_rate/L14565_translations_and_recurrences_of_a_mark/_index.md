---
name: theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark
desc: |
  A mark satisfies a nontrivial linear relation between its
  translates and one over R(n) with o(log X) exceptions through
  X exactly when it is eventually constant. This is also the
  criterion for its generating series to be D-finite.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
id: L14565
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2 on positive integers. Let f be a
  bounded real function with f(Tx)=f(x) outside a finite set,
  extended by zero on nonpositive integers. The following
  are equivalent.
  (a) f is eventually constant.
  (b) The constant one and the translates n->f(n+I), I in Z,
  satisfy a nontrivial finite linear relation over R(n) with
  fixed coefficients and o(log X) exceptions through X.
  (c) The power series sum_{n>=1} f(n) z^n is annihilated by
  a nonzero linear differential operator with polynomial
  coefficients over C.
  The equivalence fails if o(log X) in (b) is replaced by
  O(log X), as the indicator of visits to three shows.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14134, L14562]
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T10:15:17Z
---

# theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_proof|_proof]]: For positive variance use independence of affine sections.
At variance zero the deviations from the mean lie on finitely
many geometric progressions of ratio two. Distinct translates
of their union intersect only finitely often.

***

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Let $f$
be bounded and real with $f(Tx)=f(x)$ except at finitely
many positive integers. Set $f(x)=0$ at nonpositive inputs.
Assume the finite-place rational Subspace Theorem.

The following are equivalent.

1. The mark $f$ is eventually constant.
2. There are distinct fixed integer shifts $I_1,\ldots,I_s$
   and fixed rational functions $R_0,\ldots,R_s$ in
   $\mathbb R(n)$, not all zero, such that

   $$
       R_0(n)+\sum_{i=1}^s R_i(n)f(n+I_i)=0
   $$

   with $o(\log X)$ exceptions up to $X$. Count poles among the
   exceptions.
3. The power series $\sum_{n\ge1}f(n)z^n$ is D-finite. It
   satisfies a nonzero homogeneous linear differential equation
   with polynomial coefficients over $\mathbb C$.

The allowance of exceptions has the sharp order. The indicator
of visits to three vanishes with $\log_2 X+O(1)$ exceptions
through $X$ and is not eventually constant. Its translates
together with one are independent modulo eventual equality.
For comparison, the criterion for independence of the full
family of affine sections is positive variance, by
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]].

## Standing

Proved at tier 0. The [proof](_proof.md) gives the derivation.
No verification record for a higher tier is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] rules out a relation for positive variance. At zero
variance, [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] with modulus one gives a positive proportion
of first visits from above to each fixed target prime to three.
This confines deviations to finitely many odd parts.
The positive-variance case uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through L14562. At zero variance the modulus one case of
L14134 needs no such input. The library records a check of the
printed statement. In Schlickewei's formulation take rational
forms and the full number of forms at each finite prime.

## How to verify

Group the terms of the differential equation by shift.
At zero variance compare two distinct translates of the
exceptional progressions. Their intersections are finite.
Count the visits to three to check sharpness.

## Roadmap

The [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|affine criterion]] includes dilations by powers of three.
The visit indicator for three distinguishes the two criteria.
