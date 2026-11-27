---
name: theory/g1_tower/L3502_exact_prefix_ball_order
title: Exact polynomial order from one word prefix
desc: |
  A finite-difference formula gives optimal uniform dyadic precision from one prefix, with a sharp primitive degree bound.
tags: []
sources: []
id: L3502
statement: |
  Let p>=3 be odd, e in {1,-1}, and f_n=2^E_n-2^E_(n-1), where
  E_(-1)=0 and E_n are nondecreasing nonnegative integers. From f_0,...,f_M
  one knows alpha=-e f(2/p) modulo 2^sigma, where sigma=M+E_M+1.
  For every sigma>=0, integer a and nonzero z in Z[Z] of degree D,
  min_(x in a+2^sigma Z_2) v2(z(x)) equals
  min_(0<=j<=D) v2(z(a+2^sigma j)), with v2(0)=infinity.
  If z is primitive, this finite order is at most D*sigma+v2(D!).
  For every D>=1 the primitive polynomial product_(j=0)^(D-1)(Z-a-2^sigma j)
  attains that bound. Thus this is the exact best uniform valuation
  certificate from knowledge of the residue class alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Exact polynomial order from one word prefix

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3502_exact_prefix_ball_order/_proof|_proof]]: A finite-difference formula gives optimal uniform dyadic precision from one prefix, with a sharp primitive degree bound.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] explains the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks actual lifts,
primitive contents and original-bank controls.

## Roadmap

The stated construction is proved at its recorded standing. Its use in a
cofinal certificate supplier for arbitrary H1 remains open.
