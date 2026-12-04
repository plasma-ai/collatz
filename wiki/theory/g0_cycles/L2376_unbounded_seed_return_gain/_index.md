---
name: theory/g0_cycles/L2376_unbounded_seed_return_gain
desc: "A fixed difference graph has first seed returns of unbounded gain with unchanged eligible outputs and peak, including primitive positive rational closures."
tags: []
sources: []
id: L2376
statement: |
  In the signed normal/reversal graph 2^alpha V'=epsilon(3V-1163)
  with reversals allowed only at alpha>3, there are first seed returns
  Q_m from 169 to 169 of length 105+7m and total 233+10m, for every
  m>=0. Their gain is (3^105/2^233)(2187/1024)^m, their peak is
  38203, and their eligible reversed outputs are always 473,2171,1247,
  each at exponent 4. Thus gain is unbounded while these eligible data
  and the peak are fixed. There are sequences m>0 and positive even n
  tending to infinity for which Q_m Q_0^n has gain below one and gives
  primitive rational constant-height sources at H=3 with every original
  phase greater than one and unbounded gain on Q_m. The
  actual difference denominator is 1163, which does not divide 7.
  These are outside actual-height forcing-one sources and do not refute
  the E_min implication or an actual-height gain bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:44:45Z
---

# theory/g0_cycles/L2376_unbounded_seed_return_gain

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2376_unbounded_seed_return_gain/_proof|_proof]]: Exact construction and scope for L2376.

***

A crossing seed is a positive odd r with 3r<d. A first seed return has
no crossing seed at an intermediate vertex. An eligible reversed output
s is positive and satisfies 3s>=d. Both reversal eligibility and the
complete exponent word are part of the construction.

The exact head, loop and tail are retained in `return_graph.json` under the
shared evidence owner's `assets/`. The evidence checks every edge and
intermediate seed condition and reconstructs three complete rational sources
independently through the original literal cycle formula. The infinite
statement is proved by the loop and irrational-rotation argument, not by
extrapolating those three examples.

The example blocks only an unrestricted gain ceiling derived from eligible
outputs, peak and denominator alone. It does not satisfy d|2^H-1 or the
forcing-one sum conductor. Those are material missing hypotheses.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** Read [[theory/g0_cycles/L2376_unbounded_seed_return_gain/_proof|the exact construction]] and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/_index|The evidence contract gives inputs, coverage and limits]].

## Roadmap

The stated construction is complete. It leaves the actual closed-source
compensating-gain question open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|the ordinary phase-charge argument]].
