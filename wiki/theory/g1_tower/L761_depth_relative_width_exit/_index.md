---
name: theory/g1_tower/L761_depth_relative_width_exit
desc: |
  Exact run depth turns a relative real-error bound into a
  denominator lower bound and a signed literal nonvanishing test.
tags: []
sources: []
id: L761
statement: |
  Let a>d>=1 and M>=1 be integers, D=3^d, x=2^a,
  0<q=x/D<1/4, and u=2^d/D. Let c_0=1 and
  c_(i+1)/c_i in {1,2}, and put H_M=sum_(i<M)c_i z^i.
  Suppose P,Q are integer polynomials of degrees at most ell<M,
  QH_M-P is divisible by z^M, and Q(q) is nonzero. Set
  N(Q)=sum_j |Q_j|2^(-j), E=N(Q)(2q)^M/(1-2q),
  eta=|Q(q)|/E, xi=-(1-u)P(q)/Q(q), and
  V=(2q-u)/(1-2q)+(1-u)/eta. If y=A/B is reduced with
  B>0 odd and v_2(y+1)=d, then xi=y implies
  B>=2^d/V>2^d eta/(1+eta).
  In particular BV<2^d implies the nonvanishing of
  I=B(D-2^d)P^h+A DQ^h, with homogenization to degree ell.
  Along a sequence with d tending to infinity, bounded B and
  2^d eta/(1+eta) tending to infinity, I is eventually nonzero.
  No sign condition on y or xi is required. Moreover, if C bounds
  the coefficient height of Q and
  C D^ell/(1-q)<2^(aM-d), then xi itself has exact depth
  v_2(xi+1)=d, has odd reduced denominator, and that denominator
  is at least 2^d/V.
status: proved
tier: 0
lean: Collatz.L761.claim
depends_on: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L761_depth_relative_width_exit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L761_depth_relative_width_exit/_proof|_proof]]: A real tail estimate bounds the candidate value; exact 2-adic
depth then forces denominator growth, independently of sign.

***

**Area frame.** This supplies a signed literal test for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

A bounded rational value cannot have arbitrarily large exact
2-adic depth after adding one while its reduced denominator
stays bounded. Applying this fact to a polynomial row weakens
the needed relative real-error condition. For example,
eta>=2^(-theta d), with any fixed theta<1, suffices along
unbounded depths. Positivity of the row value is unnecessary.

The claim is conditional on obtaining such a row. It proves
neither uniform row selection nor exclusion of the full
logarithmic-depth family.

## How to verify

Read [_proof.md](_proof.md) and run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/_index|exact
controls]]. The universal assertion follows from the proof;
the finite controls check its normalization and its application
to a retained wrong-sign row.

## Current standing

Proved, tier 0: an author-recorded conditional result by Plasma AI.
No independent verification is asserted. The declaration named in
the `lean:` field, `Collatz.L761.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

## Roadmap

- [ ] Supply affordable rows satisfying the relative bound
      uniformly on the commissioned arbitrary binary windows.
