---
name: theory/g1_tower/L3733_positive_drift_window_finiteness
title: Positive exponential drift permits only finitely many equal-increment windows
desc: Odd affine slopes and exact source elimination prove window finiteness under a positive drift hypothesis, yielding a logarithmic mass lower bound but no H1 supplier.
tags: []
sources: []
id: L3733
statement: |
  Fix odd a>=3, c in {-1,1}, and a positive ordinary shortcut orbit
  x_t with log2(x_t)=lambda t+o(t), lambda>0. There are only finitely
  many triples (t,g,h), t>=0, g,h>=1, for which
  x_(t+h)-x_t=x_(t+g+h)-x_(t+g). If P(N) counts those triples with
  t+g+h<N and F_N=sum_(t<N)s^t u^x_t, then
  integral|F_N|^4=2N^2-N+4P(N), P(N) is eventually constant, and
  integral log(1+|F_N|^2)>=(1/2+o(1))log N.
  Positive drift is an explicit hypothesis, not a consequence of H1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# Positive exponential drift permits only finitely many equal-increment windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3733_positive_drift_window_finiteness/_proof|_proof]]: A nonzero odd elimination coefficient bounds the initial state by the two window lengths; positive drift forces both lengths to be sublinear and contradicts that bound.

[[theory/g1_tower/L3733_positive_drift_window_finiteness/evidence/_index|evidence/]]: Exact finite checks of the affine elimination, fourth-moment multiplicities and a fixed staircase source continued through a late return.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
integer affine elimination and elementary estimates, with no Subspace
Theorem or other Diophantine approximation premise.

The drift assumption excludes periodic cycles for either toll sign and
for the quinary control. This conditional mass lower bound does not
construct the upper estimate needed by the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/ternary_cascade|original H1 argument]].
No positive exponential drift follows from that argument's current inputs.

The shortcut map is T_(a,c)(x)=x/2 for even x and (ax+c)/2 for
odd x. The orbit stays in the positive ordinary integers. All graph
integrals use normalized Haar measure on the time and spatial circles.

## Roadmap

The conditional statement is closed. Without the drift hypothesis,
macroscopic window sparsity remains open; unsigned counts alone also
do not supply a complete logarithmic mass upper bound.
