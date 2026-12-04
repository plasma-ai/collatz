---
name: theory/g0_cycles/L2377_local_pair_maximum_countercontrols
desc: "Finite positive forcing-one paired trajectories at actual height realize both expanding-group and positive-mean terminal escapes, without source closure."
tags: []
sources: []
id: L2377
statement: |
  For each H in {5,21,40,49}, let B=2^H and d be the three-free part
  of B-1. There are two explicit finite paired rows, each comprising
  two positive odd forcing-one 3x+1 trajectories, sharing the same
  normalized sum, with both actual
  reduced difference denominators equal to d at every phase, and a
  differing terminal flag of exact mean clock 2H+2, on which the pair
  maximum increases. One family uses word (1^(n-1),H+1), where n is
  least with 3^n>2^(n+H); the other uses the contracting mixed word
  (2,3,1,2,H+1) with positive provisional terminal mean. All listed
  phases in the retained examples are distinct. On the latter word,
  a congruence-preserving parameter shift makes the outgoing pair
  maximum unbounded while holding the two incoming smaller phases
  fixed. These finite trajectories assert no seed reachability, closed
  source, original primitive rank or counterexample to E_min.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:44:45Z
---

# theory/g0_cycles/L2377_local_pair_maximum_countercontrols

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2377_local_pair_maximum_countercontrols/_proof|_proof]]: Exact construction and scope for L2377.

***

The pair maximum is max((S-W_0)/(2B),(S-W_1)/(2B)). The two paths
have the same exponent at normal columns; at the last column one row
reverses and the other does not. The actual mean denominator is the
same d before that last column; both physical difference rows retain
the reduced denominator d throughout the displayed finite paths.

The two mechanisms are precisely the escapes left by L2375. This
construction refutes a sign-free or gain-free local maximum decrease
from actual height, forcing one and ordinary grids alone. Complete sum
and difference closure have not been imposed. A source-conditioned
inequality can therefore remain true.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** Read [[theory/g0_cycles/L2377_local_pair_maximum_countercontrols/_proof|the exact construction]] and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/_index|The evidence contract gives inputs, coverage and limits]].

## Roadmap

The stated construction is complete. It leaves the actual closed-source
compensating-gain question open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|the ordinary phase-charge argument]].
