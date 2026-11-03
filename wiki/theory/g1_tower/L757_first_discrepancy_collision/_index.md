---
name: theory/g1_tower/L757_first_discrepancy_collision
desc: |
  A first coefficient discrepancy whose valuation is separated from
  the remaining coefficients forces a large evaluated denominator
  in any polynomial row colliding with the comparison value.
tags: []
sources: []
id: L757
statement: |
  Let a>=1, let D>2^a be odd, and put x=2^a and q=x/D.
  Let H(z) in Z[z], and let G=A/B in Q(z), where A,B are
  integer polynomials and B(0) is odd. Write
  H-G=sum_(n>=0) delta_n z^n as a formal series over Z_(2).
  Suppose j<M, delta_n=0 for n<j, v_2(delta_j)=tau,
  and v_2(delta_n)>=gamma for every n>j, where
  0<=gamma<=tau<gamma+a. Zero coefficients have valuation infinity.
  If P,Q in Z[z] have degrees at most ell, coefficient height at
  most C>=1, QH-P is divisible by z^M, Q(q) is nonzero, and
  P(q)/Q(q)=G(q), then
  v_2(Q(q))>=a(M-j)-tau and
  2^(a(M-j)-tau)<=(C D^ell)/(1-q).
  Here v_2 is normalized by v_2(2)=1.
status: proved
tier: 0
lean: Collatz.L757.claim
depends_on: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# theory/g1_tower/L757_first_discrepancy_collision

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L757_first_discrepancy_collision/_proof|_proof]]: A separated first discrepancy determines the exact valuation
of a rational comparison error, which transfers to any colliding
row and then to its coefficient height.

***

**Area frame.** This is a local arithmetic ingredient for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

The comparison measures actual equality at the rational point.
It can exclude an inexpensive row from a specified rational
comparison value. The valuation separation is essential: a
multiple of Dz-x can have a first formal discrepancy but vanish
at q. The result alone does not classify the possible comparison
values or construct an independent evaluated pair.

## How to verify

Read [_proof.md](_proof.md). Its only inputs are the unique least
valuation term and the size of a nonzero integer after clearing
the odd denominator D^ell.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|exact
evidence]] checks a colliding integer row, a separated discrepancy
with positive common valuation, and a failure of the omitted
separation hypothesis.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The executable checks test the stated identities and controls;
they are not independent verification of the general statement.
The declaration named in the `lean:` field, `Collatz.L757.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the card stays
author-recorded (tier 0).

## Roadmap

- [ ] Obtain a uniformly applicable comparison model or a priced
      correction for every collapsed pair in the logarithmic family.
