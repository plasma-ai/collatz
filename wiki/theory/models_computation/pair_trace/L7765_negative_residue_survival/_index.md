---
name: theory/models_computation/pair_trace/L7765_negative_residue_survival
desc: "For every H>=5, three negative control cycles give three positive H-step coefficient survivors in the moving interval (2^H-18,2^H-1]."
tags: []
sources: []
id: L7765
statement: |
  For each H>=5, the three positive integers 2^H-1, 2^H-5 and 2^H-17
  have shortcut 3x+1 coefficient at least one at every time u<=H.
  Hence (2^H-18,2^H-1] contains at least three H-step coefficient survivors.
  For a fixed length L>=17 and all sufficiently large H, any upper bound
  on survivor counts uniform over positive translates of length L is at least
  three. If p_H is fair H-step survival probability, the absolute nonzero
  Fourier sum for a translate containing these points is at least 3-L*p_H.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:59:17Z
---

# theory/models_computation/pair_trace/L7765_negative_residue_survival

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7765_negative_residue_survival/_proof|_proof]]: For every H>=5, three negative control cycles give three positive H-step coefficient survivors in the moving interval (2^H-18,2^H-1].

***

The [proof](_proof.md) uses three exact cycles of the minus map and the
parity conjugacy $x\mapsto-x$. It obstructs translation-uniform
estimates, not a constant depending on one fixed source interval.
The Fourier zero mode is $Lp_H$; replacing it with a selected-cut fair
mass without the cut correction is invalid.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact evidence]]
reconstructs the cycles, checks embeddings at six horizons and enumerates
the minus-map sources through $2^{22}$ for 400 steps. That finite census
finds $1,5,17$ and is not a classification of all infinite survivors.

## Roadmap

Retain original fixed sources and endpoints in a discrepancy estimate;
the moving translates do not refute such an estimate.
