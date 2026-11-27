---
name: theory/g0_cycles/L2358_three_group_ordinary_lift
desc: "Any hypothetical doubled high seed event with a prescribed root of minus one admits three neighboring groups and two positive ordinary finite rows."
tags: []
sources: []
id: L2358
statement: |
  Let H>=1, f positive odd, C=f(2^H-1), and d>3 odd and prime
  to three with d|C. Suppose a reduced odd crossing seed 0<3v<d
  has a finite exact normal 3x-d path ending at -s with terminal
  valuation ell>=2H+2. For any prescribed r with r^2=-1 modulo d,
  this event embeds in three consecutive differing-column groups
  of two ordinary positive paired 3x+f rows with one common sum path.
  Every phase has actual difference denominator d, and every cut has
  actual mean denominator d, exact binary and ternary spacings, and
  the prescribed root relation of L2354 with its changing sign.
  The central group is an absolute-order exchange. The construction
  is a finite window, asserts no closed sum or difference return,
  and preserves no pre-existing source rank or leastness.
  If such an input event exists with f=1, the lift also has f=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2358_three_group_ordinary_lift

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2358_three_group_ordinary_lift/_proof|_proof]]: Any hypothetical doubled high seed event with a prescribed root of minus one admits three neighboring groups and two positive ordinary finite rows. Exact argument and scope.

***

**Significance.** Exact incoming ternary spacing, the next binary total,
the prescribed modular root and three coupled groups do not by themselves
remove additional high seed events. Complete cyclic return is extra data.

**Dependency roles.** The construction is proved directly by affine
composition and coprime congruences. [[theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_index|L2354 identifies the necessary same-source data reproduced by this finite window]],
but no existence theorem for a source is imported from it.

## Roadmap

The conditional finite lift is established. Its 28 controls have changed
forcing and none closes its sum. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/closure_failures|Clock-compatible padding fails both full conductors in six exact examples]].
Full cyclic cancellation and the forcing-one event supplier remain open.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|The evidence contract]] distinguishes the conditional proof, exact fixtures and absent full-source conclusions.
