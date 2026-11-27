---
name: theory/g0_cycles/L11056_local_context_minimum
desc: "Local two-sided contexts force a large physical minimum in every primitive ordinary order of a fixed full-U alphabet, with a conditional finite-period exclusion."
tags: []
sources: []
id: L11056
statement: |
  Use L2729's paired anticycle, preceded by eleven fixed alpha=1 edges
  for block A and twelve for block B. Concatenate an odd number J of
  alternately reflected blocks in any order and reconstruct the physical
  exponent word. Suppose it is primitive and its positive rational unit
  source has ordinary S. If u is the minimum physical phase, then
  u>2^142 for 5<=J<513 and u>2^375 for J>=513. These conclusions do not
  assume a bound on the spread of boundary S values. Consequently, if
  every nontrivial positive ordinary accelerated 3x+1 cycle of n odd steps
  with n<2^65536 has minimum less than (2^35/3)n^2, no such source in
  this alphabet has physical odd period n<=2^170, for any odd J.
status: proved
tier: 0
depends_on: [L2729, L11055, L2920, L2921]
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:16:42Z
---

# theory/g0_cycles/L11056_local_context_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11056_local_context_minimum/_proof|_proof]]: A common smooth congruence and local growth bounds give minimum lower bounds without a global spread assumption.

[[theory/g0_cycles/L11056_local_context_minimum/evidence/_index|evidence/]]: Exact block and prefix reconstruction, local-window constants, complete small base, and nine all-root context certificates.

***

The [_proof.md](_proof.md) uses a short interval around a block containing
the physical minimum. Common forward and backward contexts strengthen
the alphabet's common smooth congruence. The argument covers every block
order and imposes no global spread condition.

**Dependency roles.**
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729 supplies the literal anticycle and block maps]].
[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|L11055 supplies the physical-prefix estimate and complete small base]],
both reconstructed by the finite evidence here. Only the final period
corollary consumes the finite minimum premise, whose derivation is given in
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's finite-range proof]]
using [[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's continued-fraction certificate]].
The elementary minimum lower bounds do not consume that premise.

**Standing.** Author-recorded proof, tier 0; its period consequence is
explicitly conditional. The minimum premise is not independently reverified.
The finite driver checks exact block data, proof constants and selected
all-root certificates on rational sources. It does not verify an infinite
minimum theorem or prove ordinary-source selection at unbounded periods.

## How to verify

Read the proof, including the conditional corollary's premise, then run
from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L11056_local_context_minimum/evidence/main.py`.
The exact integer/rational checks take under a minute and 1 GiB, write no
files, and have their scope specified in the [evidence index](evidence/_index.md).

## Roadmap

[[research/g0_cycles/full_u_weighted_selection/local_contexts|The source-selection sketch records the finite ceiling of the uniform-window estimate and the surviving word-weighted repair]].
The unbounded-period case and a decomposition of arbitrary sources into
this alphabet remain open. No legal ordinary half target is constructed.
