---
name: theory/g1_tower/residue_lifts/L3230_stabilized_pd_windows
title: "Terminating lifts of stabilized pd windows"
desc: "Every finite attained-score window occurs in a terminating integer orbit after arbitrarily deep stabilization of its original-bank residues."
tags: []
sources: []
id: L3230
statement: |
  Let an infinite formal reset word have positive depths and gaps, depth profile
  a_t, scores B_t=3a_t-2t, and attained finite future maxima at every time.
  Define pd(t) by B_t=max_(u>=t) B_u and D3(t)=max_(u>=t) B_u+2t.
  For any finite set of observed times and any nonnegative integer A, there is
  a positive integer shortcut-Collatz orbit reaching 1 that contains the same
  observed depths, pd flags, and D3 values, after a prefix whose original-bank
  dyadic precision T satisfies T-bitlen(M)>=A. Here the original depth is 1,
  M=(x_0+1)/2, and T at a later anchor is elapsed time plus its depth minus 1.
  Every least original-bank residue at or after that anchor equals the same M.
  The constructed M may depend on the window and A; no infinite realization
  of the original word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Terminating lifts of stabilized pd windows

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3230_stabilized_pd_windows/_proof|_proof]]: Complete author-recorded argument for L3230, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

Every finite attained-score window occurs in a terminating integer orbit after arbitrarily deep stabilization of its original-bank residues.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
