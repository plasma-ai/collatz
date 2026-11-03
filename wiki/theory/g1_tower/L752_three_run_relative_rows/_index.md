---
name: theory/g1_tower/L752_three_run_relative_rows
desc: |
  Explicit cheap relative rows for three runs of binary choices;
  every admissible row fails constant dominance at radius 1/2,
  and no binomial product fits the original degree budget.
tags: []
sources: []
id: L752
statement: |
  For every integer M>=64 put L=floor(5M/8) and
  h=ceil((M-1)/3). Let the M-1 transition bits be
  0^h 1^h 0^(M-1-2h), and define c_0=1,
  c_(i+1)=2^(b_i)c_i, H_M=sum_(i<M)c_i z^i.
  Set G=1+2^h z^h,
  P=(1-2z)G+z^(h+1), Q=(1-z)(1-2z)G.
  This is a coprime integral pair of degrees h+1,h+2<=L,
  height at most 3*2^h and contact at least M.
  It has N(Q)=6 and Q(q)>=3/8 for every 0<q<=1/4,
  so |Q(q)|>N(Q)(2q)^M/(1-2q) throughout that interval.
  The Taylor coefficients of P/Q have binary ratios through
  K=3h+1 coefficients and first forbidden ratio 1+2^h.
  For any other nonzero denominator V in an order-M contact
  pair U,V of degrees at most L, put v=ord_0 V and
  V_0=V/z^v. Then N(V_0)>=4|V_0(0)|. In particular
  sum_(j>=1)|(V_0)_j|2^(-j)<=|V_0(0)| is impossible.
  The same conclusion holds after any further common-factor
  cancellation. No such denominator V is a nonzero scalar
  times a monomial times a product of factors
  1-2^s z^p with p>=1 and 0<=s<=p.
status: proved
tier: 0
lean: Collatz.L752.claim
depends_on: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# theory/g1_tower/L752_three_run_relative_rows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L752_three_run_relative_rows/_proof|_proof]]: A sparse rational identity, its relative margin, and two exact selector failures.

***

**Conventions.** A bit 0 holds the coefficient and a bit 1
doubles it. The word specifies M-1 transitions, hence M
coefficients. N(V)=sum_j |V_j|2^(-j). Contact means
divisibility by z^M. The competing pairs may have integer
or real coefficients; their degree bounds are literal.

**Scope.** These are prescribed nonconstant finite windows,
not all arbitrary choice words. The negative conclusion is
about a stronger coefficient-dominance selector and the
bounded-degree binomial product class, not about relative
escape. The displayed row supplies relative escape on the
same windows.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection attack]] cannot require constant dominance at
radius 1/2, even after every priced cancellation and even
without a height restriction. The failure occurs at every
sufficiently late actual window scale by substituting its
M in this construction.

The successful denominator is a low-degree divisor of a
larger binomial product, in the class priced by
[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]].
Its full-interval relative estimate is stronger than that
class's general cofinal-band conclusion.
The exact row, contact, norm and height are explicit;
the resulting positive-realizer implication retains the
provisional premises of the relative-width sketch.

## How to verify

Read [_proof.md](_proof.md). The proof computes the first
failed transition, shows that every competing row represents
the same rational function, and derives both selector
obstructions from its denominator factors.

The finite entry point is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/main.py
```

It constructs the literal words and sparse rows, including
the actual n=11 window. The proof establishes the family;
these checks do not extrapolate from a recurrence census.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L752.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.
The uniform relative supplier for arbitrary words remains
open; L527 is not resolved.

## Roadmap

- [x] Give an affordable relative row on the exact family
  that defeats the stronger selectors.
- [ ] Extend signed relative selection beyond prescribed
  windows, using a weaker coefficient cone or a different
  structural construction.
