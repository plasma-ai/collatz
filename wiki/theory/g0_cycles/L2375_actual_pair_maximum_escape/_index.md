---
name: theory/g0_cycles/L2375_actual_pair_maximum_escape
desc: "An actual repeated-row pair has an expanding group or a flagged positive provisional mean; the contracting-group deduction retains the Rhin premise."
tags: []
sources: []
id: L2375
statement: |
  Consider a primitive positive ordinary forcing-one constant-height source
  with H>=3 whose normalized sum word repeats k>=2 times. Follow any two
  distinct actual rows around the full normalized half-word, grouped between
  successive differing-flag columns as in L2362. In a group of length n,
  total A, unsigned numerator R and gain 3^n/2^A, let M be the maximum of
  the two selected ordinary phases. If all flagged columns have negative
  provisional pair mean and (2^A-3^n)2^n>3^n, then M strictly decreases.
  Conditional on the effective measure in L328, every contracting group
  satisfies this inequality. Consequently every such row pair has either
  an expanding complete group, 3^n>2^A, or a flagged column with
  3m-(2^H-1)>0, where m is the incoming actual pair mean. A common
  normal reversal run with positive normalized endpoints r+s<=d also
  strictly decreases M. No exclusion of these two escapes or of E_min
  is asserted.
status: proved
tier: 0
depends_on: [L2374, L2362, L328]
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:44:45Z
---

# theory/g0_cycles/L2375_actual_pair_maximum_escape

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2375_actual_pair_maximum_escape/_proof|_proof]]: Exact argument and qualifications for L2375.

***

The two selected phases are y_j=(S-W_j)/(2B), B=2^H, from two actual
rows of the same source. Write W_0=m+delta and W_1=m-delta. Then
M=max(y_0,y_1)=(y_0+y_1)/2+|delta|/(2B).
A flagged column means at least one row reverses. Its provisional
normal mean is (3m-f(B-1))/2^alpha, before either flag is applied.

**Dependency roles.**
[[theory/g0_cycles/L2362_all_repetition_pair_exchange/_index|L2362 supplies the actual full-word group partition, nonzero row separation and exact binary clocks]].
[[theory/g0_cycles/L2374_half_denominator_reversal_output/_index|L2374 supplies common-reset mean nonincrease]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the strict all-denominator estimate for log_2(3)]]. Its published Rhin premise retains the source-proof qualification on that card; the new consumer does not independently verify Rhin's proof. The explicit integer group criterion does not need that import.

The conclusion is a necessary alternative on each complete actual row pair.
It preserves original primitive rank and creates no smaller ordinary cycle.
A primitive normalized sum has no second actual row and is outside this
argument. Finite forcing-one controls realize both escapes locally (L2377).


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** Read [[theory/g0_cycles/L2375_actual_pair_maximum_escape/_proof|the complete argument and its scope]] and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/_index|The evidence contract states the exact finite coverage and dependencies]].

## Roadmap

The stated result is complete at its stated scope. The full-source compensating
gain bound and primitive-sum cancellation remain open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|the ordinary phase-charge argument]].
