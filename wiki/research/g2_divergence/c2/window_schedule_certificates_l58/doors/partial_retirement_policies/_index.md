---
name: research/g2_divergence/c2/window_schedule_certificates_l58/doors/partial_retirement_policies
desc: |
  Open door: the per-class partial-retirement policy family.
  Definition G1 allows each window cell to retire any nonnegative
  integer amount per class; every certificate in the recorded
  searches uses binary per-cell retirement (all or nothing). The gap
  to the Krasikov-Lagarias 0.84 reference is plausibly partly policy
  richness (partly search caps): a per-class or LP-style schedule
  search is the recorded extension if the binary ladder stalls.
  Status: open.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:46:58Z
---

# research/g2_divergence/c2/window_schedule_certificates_l58/doors/partial_retirement_policies

[[research/g2_divergence/c2/window_schedule_certificates_l58/doors/_index|..]]

***

Definition G1 deliberately admits per-class partial retirement -- rho(e,o)_d any
nonnegative integer up to the arriving flow, chosen per class d -- because that
is the generality the claim reads in the difference-inequality iteration of
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias
2003]] (a mechanism-level correspondence, not an exact reproduction of their
system): their linear programs carry real-valued weights c_k^m for each
parameter lambda, the search for the largest feasible lambda being a nonlinear
programming problem (printed pages 2 and 4), not an all-or-nothing stop rule.
Every certificate computed under this claim, by contrast, comes from the binary
per-cell family (retire the whole vector at a window cell, or none of it),
typically in threshold form (retire at every window cell of depth at least d0). The soundness theorem never uses binariness, so the
richer family is certified sound already; it is simply unexplored.

Why it plausibly pays: at a merge-heavy cell the odd-merge term amplifies total
mass, and a binary schedule must choose between freezing the whole vector
(losing all further amplification) and forwarding the whole vector (losing the
guaranteed retired value). A per-class split can freeze exactly the classes
whose onward amplification is weak (e.g. classes feeding dead or unavailable
lifts) while forwarding the rest. The windowed ladder reaches about 82 percent
of the Krasikov-Lagarias 0.84 reference at k = 9 with binary schedules; the
residual gap is plausibly split between search caps (the
[[research/g2_divergence/c2/window_schedule_certificates_l58/doors/o_cap_sweep_completion/_index|o_cap_sweep_completion
door]], the compute-only completion program) and this policy family.

Concrete openings, in increasing ambition: (a) per-class threshold
policies (each class gets its own d0) -- a modest search-space
blowup with the existing engine shape; (b) LP relaxation per window:
fix the window and depth cap, treat rho as rational unknowns, and
maximize r under the flow and certificate constraints -- the
constraints are linear in rho for a fixed weight vector c, so
alternating (c, rho) optimization is the natural search, with exact
rational certification of any incumbent by the existing verifier
path (rationals clear to integers by homogeneity, Definition G1
Remark (b)); (c) the full Krasikov-Lagarias analog: joint
nonlinear optimization of weights and schedule, certified after the
fact by the exact rational test r^q >= Bhi^p.

Nothing in this door changes the claim's statement: any schedule the
search finds is already inside Definition G1, and its exponent is
certified by the existing soundness theorem.
