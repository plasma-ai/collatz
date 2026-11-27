---
name: theory/spine_potential/paid_excursion/L11390_dominant_window_certificate
title: "L11390: Dominant window certificates pay the original"
desc: "A zero relation among carry windows gives integral divisibility; dominance and the original bound give a conditional exclusion."
tags: []
sources: []
id: L11390
statement: |
  Let p>q>=2 be coprime integers, let c>=1 and A>=0 be integers, and
  qZ_(s+1)=pZ_s+c a_s on the required finite interval, with
  positive integer Z_s and integers 0<=a_s<=A. Let finitely many
  integer x_s at nonnegative positions s, not all zero,
  satisfy sum_s x_s a_(s+i)=0 for
  0<=i<L, where L>=1. Put W=sum_s x_s Z_s, T=max{s:x_s!=0},
  C=x_T, rho=p/q, and tau=sum_(s<T)|x_s|rho^(s-T).
  Then q^L divides W. If tau<|C|, then
  0<(|C|-tau)Z_T<=|W|<2|C|Z_T, so
  q^L<2|C|(Z_0+cA/(p-q))rho^T.
  In particular no such dominant certificate has
  2|C|(Z_0+cA/(p-q))rho^T<q^L.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# L11390: Dominant window certificates pay the original

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_proof|_proof]]: Window cancellation, positive growth, and the exact scope of the full-alphabet control.

***

This is an author-recorded conditional certificate consumer. Read the
[proof](_proof.md). It does not construct an affordable relation. The
full ceiling alphabet obeys the same consumer and has actual infinite
positive orbits; that control does not obey the additional binary
identities used by possible binary-sensitive constructions.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|retained evidence]]
checks the equality case in the intermediate triangle inequality and
the sign and alphabet controls. No independent examination is claimed.

## Roadmap

The conditional implication has no open proof obligation at author
standing. The existence and full cost of a suitable binary relation
remain open, as in
[[theory/spine_potential/paid_excursion/L11389_native_delayed_polynomial_lifting/_index|the delayed lifting problem]].
