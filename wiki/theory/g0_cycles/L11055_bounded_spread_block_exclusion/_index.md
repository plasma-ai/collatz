---
name: theory/g0_cycles/L11055_bounded_spread_block_exclusion
desc: "Conditional exclusion of every primitive order of a fixed full-U two-block alphabet whose boundary S values have spread at most five, including all mechanical balanced orders."
tags: []
sources: []
id: L11055
statement: |
  Use the paired anticycle of L2729, with eleven preceding fixed alpha=1
  edges for block A and twelve for block B. For an odd number J of blocks,
  concatenate alternately reflected copies in any order and reconstruct
  the two physical halves. Suppose the resulting positive rational unit
  source has a primitive physical exponent word. At its block boundaries
  put S=P+Q in the usual same-source half decomposition. Assume that every
  nontrivial positive ordinary accelerated 3x+1 cycle of n odd steps has
  minimum u>=33, u<(2^35/3)n^2 when n<2^65536, and
  u<(2^18433/3)n^(17/3) for every n. If the largest boundary S is at most
  five times the smallest, the source cannot have ordinary S. In particular,
  put theta=log(2^43/3^27)/log(3/2), m=floor(theta J), and order the blocks by
  b_i=floor((i+1)m/J)-floor(i m/J), with 0=A and 1=B. Every such mechanical
  source has boundary spread less than five and lacks ordinary S under the
  same minimum premises, including when its displayed word is imprimitive.
status: proved
tier: 0
depends_on: [L2729, L2920, L2921]
created: 2026-10-28T22:40:00Z
updated: 2026-10-28T23:16:42Z
---

# theory/g0_cycles/L11055_bounded_spread_block_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_proof|_proof]]: Two-sided block spacing, exact physical prefix bounds and the retained ordinary minimum estimates exclude every order with boundary spread at most five.

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence/_index|evidence/]]: Exact paired-block reconstruction, every physical prefix coefficient and the complete positive one- and three-block finite base.

***

The [_proof.md](_proof.md) uses long shared contexts in both directions.
Its language count covers every block order with the stated spread; it is
not restricted to a bounded number of exceptional blocks.

**Dependency roles.**
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729 supplies the literal paired blocks, full U and the three-block finite case]].
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies the global ordinary-cycle minimum estimate and the finite-range derivation]].
The latter derivation consumes
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's finite continued-fraction certificate through L2921]],
independently of L2920's restricted cycle-exclusion conclusion. The finite
bound in this statement is stronger than L2921's displayed global bound;
its precise derivation is identified in the proof.

**Standing.** Author-recorded conditional proof, tier 0. The minimum premises
retain their author standing and are not independently reverified here.
The finite evidence checks the literal blocks, prefix coefficients and
small cases. It does not certify the infinite minimum estimates or remove
the spread hypothesis. No ordinary half-target supplier is claimed.

## How to verify

Read the proof and its named minimum premises, then run from the repository
root `uv run --no-sync python -O wiki/theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence/main.py`.
The finite checks use exact integers and fractions, take under a minute and
256 MiB, and write no files. Their scope is described in the
[evidence index](evidence/_index.md).

## Roadmap

The stated conditional exclusion is complete at author standing.
[[theory/g0_cycles/L11056_local_context_minimum/_index|The local-context theorem removes the spread hypothesis in a conditional finite-period range]].
[[research/g0_cycles/full_u_weighted_selection/local_contexts|The ordinary-source selection sketch still needs an unbounded-period supplier]],
and a decomposition covering arbitrary physical words. Neither follows from
these fixed-alphabet theorems.
