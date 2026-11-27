---
name: theory/g1_tower/L3921_pd_geometry_completed_mass
desc: Consecutive present-dominated times obey an exact block relation, and ordinary positive growth gives a positive completed-run mass under H1.
tags: []
sources: []
id: L3921
statement: |
  For the positive shortcut map, let Y_t=T^t(n)+1, d_t=v2(Y_t),
  f_t=3d_t-2t, and call t present-dominated (pd) when f_t=max_(j>=t) f_j.
  Put alpha=log_2(3), kappa=(5-3alpha)/5. Every suffix maximum exists.
  The number N_pd(T) of pd times in [0,T] satisfies
  5*N_pd(T)>=(5-3alpha)*(T+1)-3*log_2(n+1).
  If t<t' are consecutive pd times and E=d_t>0, then t'<t+E implies
  t'=t+1. Otherwise, for g=t'-t-E,
  0<=eta=5E+2g-3d_(t')<=5, with eta<=4 when t'>t+1.
  Under H1 (pd depths tending to infinity), let M(T) be the sum of
  the full lengths of maximal odd runs containing a pd time and
  completed by T. Then M(T)>=(kappa/alpha)*T-O_n(1).
  Neither ternary phase mass nor an o(T) maximum window length is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T09:37:48Z
---

# theory/g1_tower/L3921_pd_geometry_completed_mass

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3921_pd_geometry_completed_mass/_proof|_proof]]: Proof and scope of L3921.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed or formally verified.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|occupied-source argument]] explains how this result constrains the source-descent sketch and what remains open. No whole-H1 conclusion follows.

## How to verify

Read the complete [argument](_proof.md) and run the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|shared exact evidence]] from the repository root. The finite checks exercise the stated controls and do not prove an infinite forcing assertion.

## Roadmap

The statement is closed at author standing. A paid incoming word on an arbitrary fixed H1 source remains open.
