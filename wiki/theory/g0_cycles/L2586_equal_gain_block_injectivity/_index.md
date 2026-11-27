---
name: theory/g0_cycles/L2586_equal_gain_block_injectivity
desc: 'L2586: a primitive positive unit integer cycle cannot repeat an aligned exponent block when all blocks have the same length and total.'
tags: []
sources: []
id: L2586
statement: >-
  Suppose a primitive cycle of positive odd integers satisfies
  2^e_i x_(i+1)=3x_i+1 with all e_i>=1. If its cyclic exponent
  word is partitioned into t aligned blocks each of length l and
  exponent sum e, then these t block words are pairwise distinct.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2586_equal_gain_block_injectivity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2586_equal_gain_block_injectivity/_proof|_proof]]: Closed block height, an explicit power gap from Rhin with a finite reduction, and uniqueness of an odd integer residue representative.

***

The [proof](_proof.md) puts every block-boundary value in (0,2^(e+1)).
Each block's required odd-input residue has at most one representative
there, so a repeated block would repeat an actual vertex.

**Verification record.** Author-recorded derivation, tier 0, consuming
the published Rhin proposition on p. 160 of the 1987 source. The
[[../library/rhin_1987_pade_effective_measures/proposition|source record]]
is claims checked, proof not verified; that qualification is inherited
here. No independent review or formalization of this claim is retained.
The exact finite range and the tail induction inequalities are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`
from the repository root. That program does not verify Rhin's theorem.

## Roadmap

The aligned equal-gain statement is proved with the named published
input. A decomposition reaching general words is open; the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression|record-period
obstruction]] rules out one attempted all-contracting extension.
