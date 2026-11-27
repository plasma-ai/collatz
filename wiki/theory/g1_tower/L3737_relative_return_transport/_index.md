---
name: theory/g1_tower/L3737_relative_return_transport
title: Normalized transport of complete relative return weights
desc: Geometric mixing of relative graph weights gives a normalized correction with an exact new-metric saving, a certified source-3 return improvement, and paid time normalization and periodic controls.
tags: []
sources: []
id: L3737
statement: |
  For a finite positive integer graph F_N=sum_(t<N)s^t u^x_t, write
  W_(N,d)=1+|F_N(s,u^d)|^2, M_N=integral log W_(N,1), and let
  A_(N,d) be its canonical time outer factor, positive at time zero.
  For 1<=N<M, odd a>=3 and R_d=W_(M,d)/W_(N,d), the time-Hardy
  multiplier h=exp(M_N/2)(A_(M,a) A_(N,2)/(A_(M,2) A_(N,a)))^(1/2)
  /A_(N,2) has zero integrated logarithmic normalization and complete
  energy exp(M_N) integral sqrt(R_2 R_a) in the cut-M, scale-two graph.
  Its saving from the retained old optimizer is exp(M_N) S, where
  S=(1/2)integral(sqrt(R_2)-sqrt(R_a))^2. At the literal ternary
  source 3, cuts 2 and 5, this energy is at most
  (2514-961 beta)/360<1491/250<6, beta=(3-sqrt(5))/2, while the
  old correction costs (36-14 beta)/5>6. The general normalized
  update and its time-only outer normalization have exact energy
  e_next=e_old+Delta-S_new-K. Adding the time-only restart subtracts
  J>=0 and gives energy at most 2+2k+2p on a source with preperiod k
  and period p. All norms include every added and terminal coefficient;
  no cofinal H1 upper bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:00:27Z
updated: 2026-10-28T04:00:27Z
---

# Normalized transport of complete relative return weights

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3737_relative_return_transport/_proof|_proof]]: Canonical time outer factors give the relative-weight correction, an exact rational Fourier certificate, and a full iterative balance with time-only periodic controls.

[[theory/g1_tower/L3737_relative_return_transport/evidence/_index|evidence/]]: Exact quadratic-field Fourier coefficients and retained rational cosine trials certify the full source-3 return improvement; literal periodic products retain all terminal rows.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
normalization and full energy, certifies the stated one-cosine saving, and
retains the complete time correction and restart. The
[exact evidence](evidence/_index.md) recomputes the Fourier coefficients and
checks a larger retained rational trial. No numerical quadrature is used
to certify the inequalities.

**Scope.** The multiplier is time-Hardy with a spatial parameter. Its
normalization is integral log|h(0,u)|=0; it need not be spatially analytic
or have a prescribed bidisk-origin coefficient. The original mass is
bounded by its energy through Haar invariance and Jensen. Changing a
spatial scale does not supply a new source to an infinite-orbit consumer.

**Role.** This construction passes the complete return that defeats
unmodified transport in
[[theory/g1_tower/L3736_complete_return_energy_overrun/_index|L3736's source-3 overrun]].
It complements the
[[theory/g1_tower/L3735_centered_outer_corrections/_index|centered complete-Gram construction]].
Both are compared in the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|same-source cumulative sketch]].
These are contextual connections, not premises of this proof.

## Roadmap

The finite-return construction, strict improvement, and periodic controls
are proved. A cumulative bound on one ordinary H1 source remains open.
Positive savings must be compared with the complete signed forcing in
each new metric.
