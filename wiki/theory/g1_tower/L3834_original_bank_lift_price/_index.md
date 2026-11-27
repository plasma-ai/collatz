---
name: theory/g1_tower/L3834_original_bank_lift_price
desc: Moving a fixed-source residue through complete affine prefixes preserves its evaluation ideal and the outside price of a nonzero local toll.
tags: []
sources: []
id: L3834
statement: |
  Let out_q remove factors two and q. Fix an odd prime q,
  integers M,R and I>=1 with gcd(I,2q)=1,
  and let g=gcd(I,M-R). The values UM+V of integer pairs satisfying
  UR+V=0 modulo I form exactly the ideal g Z. If
  2^n B=q^o M+C is an integer affine prefix, with n,o>=0, and
  R_B=(q^o R+C)2^(-n) modulo I, then gcd(I,B-R_B)=g.
  Every local form uB+v pulls back exactly to
  (u q^o M+uC+v2^n)/2^n, with equivalent residue membership.
  For nonzero integers A,s and a nonzero integer w whose prime
  factors belong to {2,q}, a lattice form of value swA exists
  iff g/gcd(g,A) divides out_q(s). The least positive such
  multiplier s is g/gcd(g,A). Separately, for integers z>0,y,t,c
  with y and y+ct nonzero, t!=0, put C_t=out_q(t),
  g0=out_q(gcd(y,z)), gc=out_q(gcd(y+ct,z)). Then
  gcd(g0,gc)=gcd(g0,c C_t); retaining g0 as a divisor of gc is
  equivalent to g0/gcd(g0,C_t) dividing c.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:39:03Z
---

# theory/g1_tower/L3834_original_bank_lift_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3834_original_bank_lift_price/_proof|_proof]]: Evaluation ideals, exact affine pullback and the common-divisor transition under a signed transfer.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) keeps the
original evaluation ideal through every affine prefix. A short local
identity is not automatically a small nonzero form in this ideal.
The result states a divisibility price; it does not subtract that price
from a final grouped arithmetic norm without recomputing that norm.

The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/_index|complete-row application]]
uses the price to identify the missing local-form input and then allows
large, fully charged coefficients in the endpoint-capture construction.
The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/evidence/_index|finite evidence]]
reconstructs original-source pullbacks and local recurrences on the deep
and CRT integer fixtures, checks a nontrivial g=26827 example with unit
tolls, and tests the exact old-to-new gcd transition.

## Roadmap

The algebraic statement is proved at author standing. A useful nonzero
form with a fully paid coefficient bound on the selected actual H1
prefixes remains missing; a larger outside coefficient alone does not
settle its final primitive norm.
