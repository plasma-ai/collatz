---
name: theory/models_computation/pair_trace/L10713_framed_hankel_recurrence
desc: "Consecutive zero Hankel determinants give a proper recurrence on an explicit inner frame."
tags: []
sources: []
id: L10713
statement: |
  Let M,L>=1 be integers and x_0,...,x_(L+2M-1) positive real numbers.
  Set D_r(k)=det(x_(k+i+j))_(0<=i,j<r), with D_0(k)=1.
  If D_(M+1)(k)=0 for every 0<=k<L, then for some 1<=r<=M,
  setting a=M-r, there are real coefficients f_0,...,f_r with
  f_0 f_r !=0 and sum_(j=0)^r f_j x_(a+i+j)=0 for
  every 0<=i<L+r. The recurrence is asserted on precisely the
  inner frame x_a,...,x_(a+L+2r-1), not on all original endpoints.
  For rational endpoints the coefficients may be taken integral.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:08:12Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10713_framed_hankel_recurrence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/_proof|_proof]]: Condensation, overlapping invertible minors and a terminal native counterexample locate the frame.

[[theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/evidence/_index|evidence/]]: Native terminal counterexample, exhaustive small frames and paid periodicity thresholds.

***

The [proof](_proof.md) retains the exact endpoint loss in the descent through
singular Hankel minors. A native positive shortcut witness shows why the
recurrence need not extend to the whole original interval. For a two-carry
common-ratio history, the framed recurrence also gives a finite-state
periodicity threshold and an original-source bound at each fixed order.

## Standing and verification

Author-recorded, tier 0, with no independent review or Lean warrant.
[Exact evidence](evidence/_index.md) checks condensation, the native witness,
and the repaired conclusion on a declared finite binary-carry domain.
The general statement is proved algebraically, not by enumeration.
The bound leaves open growing recurrence orders whose state-count threshold
exceeds the available interval; it is not a repetition supplier for L529.

## Roadmap

The stated proposition is closed at author standing. Growing recurrence
orders, whose state-count threshold can exceed the available interval,
remain open.
