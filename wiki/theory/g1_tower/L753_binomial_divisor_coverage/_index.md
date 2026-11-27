---
name: theory/g1_tower/L753_binomial_divisor_coverage
desc: |
  Rational divisors of arbitrary dyadic binomial products form a
  subexponential denominator class and cannot cover every binary window.
tags: []
sources: []
id: L753
statement: |
  Let B_L be the rational polynomials B with B(0)=1 and degree
  at most L that divide some finite product of factors
  1-2^s z^p, where p>=1 and 0<=s<=p are integers. The
  degree of that larger product is unrestricted. Put
  J=ceil(L^(1/7)) and T=floor(L/(J+1)). For L>=1,
  |B_L| <= (L+1)^(4J^6) (T+1)(4L^6)^T
  =2^(O(L^(6/7) log(L+1))).
  For M>L and c_0=1, c_(i+1)=2^(b_i)c_i with M-1
  binary transitions, the number of words admitting a nonzero
  contact pair P,Q of degrees at most L, with QH_M-P=0
  mod z^M and Q a scalar times z^v times an element of B_L,
  is at most (L+1)|B_L|2^L. Thus for L=floor(5M/8)
  this class misses some words at every sufficiently large M,
  even without any coefficient-height restriction. The disjoint
  shifted logarithmic-depth windows admit one infinite choice
  word missed at every sufficiently late window.
status: proved
tier: 0
lean: Collatz.L753.claim
depends_on: []
created: 2026-10-20T22:22:04Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L753_binomial_divisor_coverage

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L753_binomial_divisor_coverage/_proof|_proof]]: Polynomially many irreducible types give subexponential contact coverage.

***

**Conventions.** Divisibility is in Q[z]. Repeated factors are
allowed. A scalar is nonzero, and v is a nonnegative integer.
The finite word has M-1 transitions and M coefficients.

**Scope.** This excludes a particular structural denominator
class. It neither disproves relative escape for arbitrary
denominators nor restricts all denominators whose roots have
modulus between 1/2 and 1. No root-location conclusion is
assumed for a general binary contact model.

## Significance

The cancelled geometric factor in
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]]
supplies a successful denominator beyond products whose
original degree fits L.
[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]]
prices every contact row in the larger rational-divisor
class. The present result proves that the class still
cannot give universal coverage, with no height restriction.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection attack]] must therefore allow poles outside this
class. Its weaker coefficient cone does allow them; its
uniform affordable feasibility remains open.

## How to verify

Read [_proof.md](_proof.md). The proof bounds the number
of irreducible factors by elementary algebraic norms and
cyclotomic degrees, then counts contact words.

The finite entry point is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/main.py
```

It checks exact integer bounds and selected boundary factors.
It does not enumerate the denominator class or claim that a
finite sample proves the asymptotic coverage obstruction.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L753.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins are retained, and no independent whole-statement
fidelity audit or other independent review is retained, so the card
stays author-recorded (tier 0).
The full relative-width supplier and L527 remain open.

## Roadmap

- [x] Count the enlarged divisor class with no bound on its
  unreduced product degree.
- [ ] Construct affordable relative rows using unrestricted
  signed denominators for every choice word.
