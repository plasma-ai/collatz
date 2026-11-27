---
name: theory/g1_tower/L8892_paid_polynomial_contact_box
title: "A paid integer box for polynomial contact"
desc: "A collision constructs one complete polynomial contact and bounds its full weighted norm, without a specialization nonvanishing claim."
tags: []
sources: []
id: L8892
statement: |
  Let f be a formal power series with nonnegative integer coefficients,
  q=2/3, and let
  D,L,N be integers with D>=1, 0<=L<N. Put n=D(L+1), m=N-L,
  and r=n-m>0. Let K>=1 bound every
  coefficient of f^j through degree N, for 1<=j<=D. If the nonnegative
  integer h satisfies r h>m log_2(nK+1), there is a nonzero
  P(X,Z)=sum_(j=0)^D A_j(X)Z^j with integer A_j of degree at most L,
  P(X,f)=0 mod X^(N+1), and |A_(j,i)|<2^h for j>=1. With
  F_L=sum_(i<=L) f_i q^i and
  W=sum_(j=0)^D sum_(i=0)^L |A_(j,i)|2^i3^(L-i), one has
  W<=3^(L+1)2^h(D+sum_(j=1)^D F_L^j).
  Also ||A_j||_1<=(L+1)2^h for j>=1 and
  ||A_0||_1<=D(L+1)^2 2^h K. Nonzero P(q,f(q)) is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:36:10Z
---

# A paid integer box for polynomial contact

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8892_paid_polynomial_contact_box/_proof|_proof]]: A collision constructs one complete polynomial contact and bounds its full weighted norm, without a specialization nonvanishing claim.

***

This is a first-vector statement. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact|quadratic construction and growing branch accounting]]
apply it to the strict Thue-Morse source and keep the specialized
nonvanishing gap separate. A formal H1 source can have coefficients
too large for that subexponential calibration.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) gives the complete argument.
The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|complete-source specialization sketch]] states
which open supplier this result supports and why L527 remains open.

## How to verify

Read the proof and its scope. The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable contact evidence]]
replays the retained finite witnesses, their full costs, and original
integer roots; it does not verify an infinite quantifier by computation.

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining gap at its author-recorded
standing. The cofinal paid specialization estimate in the linked sketch
is a separate open problem.
