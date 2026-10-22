---
name: theory/g1_tower/L751_binomial_relative_rows
desc: |
  Rational divisors of dyadic binomial products give cheap relative
  contact rows on a cofinal band, with a smaller height bound after gcd removal.
tags: []
sources: []
id: L751
statement: |
  Let M>=8, 0<=L<=floor(5M/8), c_0=1 and
  c_(i+1)/c_i in {1,2} for 0<=i<M-1, and set
  H_M(z)=sum_(i<M)c_i z^i. Let Q in Q[z], with Q(0)=1
  and degree h<=L, divide a finite product of factors
  1-2^s z^p, where p>=1 and 0<=s<=p are integers.
  The degree of that larger product is unrestricted.
  Put P=(QH_M)_(<=L), and assume QH_M-P=0 mod z^M.
  The pair is integral and has coefficient height at most 4^L.
  After dividing its primitive polynomial gcd G, of degree g,
  the pair P_0,Q_0 still has contact M, has degree at most L-g,
  and has coefficient height at most 4^(L-g).
  For every 0<q<=1/5 it satisfies
  |Q_0(q)|>N(Q_0)(2q)^M/(1-2q), where
  N(V)=sum_j |V_j|2^(-j).
  If Q itself is a product of the displayed binomials and
  m is the multiplicity of the pair (1,1), the same strict
  inequality holds for the unreduced denominator Q at every
  0<q<=1/4 whenever M-h-m>=2.
  For d=n+6 and q_n=2^(floor(log_2(3^d))-2)/3^d,
  the band 1/8<q_n<=1/5 occurs cofinally.
status: proved
tier: 0
depends_on: [L750]
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# theory/g1_tower/L751_binomial_relative_rows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L751_binomial_relative_rows/_proof|_proof]]: Coefficient prices and root products for binomial contact rows.

***

**Conventions.** A multiset repeats a factor with its indicated
multiplicity. The empty product is 1. Polynomial gcds are primitive
integer polynomials, up to sign. Contact means divisibility by the
indicated power of z, and height means the largest absolute coefficient
of either polynomial. A constant denominator has no roots.

**Scope.** Existence of the divisor denominator and its exact contact
are hypotheses. This is a priced supplier on that class, not a theorem
that every binary window belongs to it. The cofinal band must contain
cofinally many windows carrying the hypothesized annihilator.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
argument]] can use any rational divisor of a product of periodic factors without
first proving that all affordable rows share one rational function.
Its exp(O(M)) height fits the larger D^(M/4)exp(O(M)) allowance.
The conclusion survives every common polynomial cancellation here
because the remaining denominator roots still have modulus at least
1/2. This is a special property of this class, not a general rule for
gcd removal.

[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]]
proves that this entire divisor class, even with common monomials,
cannot cover all binary words at the stated degree. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|selection
analysis]] pursues signed coefficient selection outside this class.

## How to verify

Read [_proof.md](_proof.md) for the coefficient prices and strict
relative inequalities. The root-product estimate and cofinal-band
argument also appear in the author-recorded
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]].

Run the directed exact controls with:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/main.py
```

These include repeated factors, their gcd cancellation, delayed
binary prefixes, and a signed row outside the nonnegative recurrence
restriction. They do not enumerate recurrence starts or prove
universal selection by finite testing.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI, using L750
at tier 0. No independent review or Lean verification is asserted.
No whole-target exclusion or signed-rational irrationality is claimed.

## Roadmap

- [x] Price this annihilator class and preserve relative escape under
  all common-factor cancellations on the selected band.
- [ ] Supply affordable signed rows for the binary words not covered
  by this class, within the full relative-width argument.
