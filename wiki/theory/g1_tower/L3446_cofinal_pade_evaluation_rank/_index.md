---
name: theory/g1_tower/L3446_cofinal_pade_evaluation_rank
desc: Every nonrational formal series has cofinally many released Pade spaces of evaluation rank two.
tags: []
sources: []
id: L3446
statement: |
  Let Phi be a formal power series over Q, let V(D,L) consist of pairs
  (P,Q) of degree at most D with Q Phi-P of formal order at least L, and let L_D be
  nondecreasing integers with L_D>D, L_D-D tending to infinity, and
  L_(D+1)<=2D+1 eventually. For every nonzero rational x, evaluation
  on V(D,L) has rank delta(D,L)=dim V(D,L)-dim V(D-1,L), independent
  of x. The series Phi is rational if and only if delta(D,L_D)=1
  eventually. Thus every nonrational Phi has delta(D,L_D)=2 for
  infinitely many D. In particular this holds for L_D=floor(tD)+1,
  1<t<2. Every reset parameter series of an H1 tape is formally
  nonrational, including tapes with intermediate shallow anchors.
  No size bound, bound on gaps between these D, or prescribed moving-window
  rank assertion is made. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577, L3444]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3446_cofinal_pade_evaluation_rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_proof|_proof]]: A fixed-order evaluation kernel and overlapping Pade spaces prove cofinal rank two.

[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence/_index|evidence/]]: Exact finite rank interfaces, rational controls and a lacunary multiplier-five example.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in
[_proof.md](_proof.md); finite exact checks are not independent verification.

**Dependency roles.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies
the complete-anchor interpretation of H1]], and
[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the original-bank
parameter series and its support gaps]]. The general formal-series theorem
uses neither orbit premise.

The conclusion concerns the full rational space. It does not put two independent
evaluations in a short coefficient body. An independently cofinal size sequence
need not intersect these rank-two indices cofinally.

**Controls and integrality.** Rational formal series, including all three
constant-bank cycle series, have eventual rank one. The bounded-digit
rational-value control is formally nonrational, so cofinal rank alone does not
exclude an integer bank. No positive integer is used in the formal theorem;
the later norm step must use one original integer.

**How to verify.** Read the proof and run from the repository root:
`uv run --no-sync python wiki/theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence/main.py`.

## Roadmap

The cofinal formal-rank statement is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning|short-family argument]] keeps arithmetic size and
simultaneous rank-size selection open.
