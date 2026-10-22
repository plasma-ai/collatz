---
name: theory/g1_tower/L750_primitive_pole_certificate
desc: |
  General common-factor removal costs only an exponential in degree.
  A quantitative pole exclusion then certifies relative escape,
  including a conditional common-function branch of the contact kernel.
tags: []
sources: []
id: L750
statement: |
  Let 0<=L<M be integers, let H in Z[z] have constant
  coefficient 1, and let
  P,Q in Z[z], Q nonzero, have degree at most L<M,
  coefficient height C and QH-P=0 mod z^M.
  Divide their primitive polynomial gcd G to obtain P_0,Q_0,
  and put g=deg G, v=ord_0 G. The quotient pair is integral,
  has degree at most L-g, contact at least M-v, and height
  at most 2^L sqrt(L+1) C.
  For any nonzero complex polynomial Q_0 of degree s with
  all roots of modulus at least R>q>0,
  |Q_0(q)|/sum_j |(Q_0)_j|2^(-j)
  >=((R-q)/(R+1/2))^s.
  In particular, if 1/8<q<1/4, R=2/5 and
  2^(K-1)>=6^s, its relative escape inequality at contact K
  is strict.
  Finally put r=M-L-1, t=2L+2-M. Suppose a set of integer
  contact pairs as above, each of height at most C, spans
  a space of dimension at least t-E, with E>=0 and t-E>=1,
  and every two pairs have zero polynomial determinant.
  One of these pairs, after general gcd removal, satisfies
  relative escape at its retained contact and has the stated
  quotient height bound under either of these hypotheses:
  (a) 1/8<q<1/4, every root of the reduced common denominator
  has modulus at least 2/5, and 2^(M-1)>=6^(r+E);
  (b) 1/8<q<251/2000, every such root has modulus at least
  1/7, and (749/1000)(27/1000)^(r+E)>(251/1000)^M.
  For d=n+6, D=3^d, q_n=2^(floor(log_2 D)-2)/D,
  the interval in (b) contains q_n for cofinally many n.
  If also M=ceil(16*2^n/d), L=floor(5M/8), E=O(M/d)
  with a fixed implied constant, the numerical inequalities
  in (a) and (b) hold for every sufficiently large n.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-20T20:00:29Z
---

# theory/g1_tower/L750_primitive_pole_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L750_primitive_pole_certificate/_proof|_proof]]: A self-contained factor-height estimate, root product bound,
and common-function dimension argument with explicit contact loss.

***

**Conventions.** Polynomial gcds are primitive integer polynomials,
up to sign; joint integer content can also be removed. Contact
means divisibility by the indicated power of z. A zero numerator
has degree minus infinity. A constant denominator has no roots
and satisfies the root hypothesis vacuously.

**Scope.** The common-function and root hypotheses are explicit
conditions. This result supplies neither for arbitrary binary
windows. General gcd removal does not preserve relative escape;
the quotient denominator must be tested or covered by the root
bound. No sign conclusion for a rational seed of arbitrary sign
is claimed.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
sketch]] can discard all exact common polynomial factors at an
exp(O(M)) coefficient price. This removes the common factors in
the constant-word example of
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]],
but is not by itself a selection theorem.

If the short rows share one rational function, their dimension
bounds the degree plus initial contact loss of its primitive
representative. The root bound then yields the required relative
inequality, with the correct coefficient and contact prices.
Selecting a fixed cofinal band of q_n weakens the sufficient
root radius from 2/5 to 1/7. This selection does not restrict
the binary choices. The structural hypotheses must still hold
cofinally within the selected band; unrelated cofinal sets
cannot be intersected without proof.
An implication based only on equality of values at q would not
meet the polynomial-determinant hypothesis.

## How to verify

Read [_proof.md](_proof.md). It proves the coefficient bound,
the root product estimate and the dimension calculation.
No source theorem about dyadic recurrences is assumed.

Run the finite controls with:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/_index|evidence]]
also retains coprime bad rows, so gcd removal cannot silently be
read as a general supplier.

## Current standing

Proved, tier 0: an author-recorded conditional and quantitative
argument by Plasma AI. The elementary coefficient and root
estimates are proved in full. No independent review or Lean
verification is asserted. The common-function and pole conditions
remain unproved for the arbitrary-choice logarithmic family.

## Roadmap

- [x] Price general gcd removal and derive the conditional
  common-function certificate.
- [ ] Establish an applicable selection or recurrence theorem
  for arbitrary binary windows, or replace this branch.
