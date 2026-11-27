---
name: theory/g0_cycles/L12165_sparse_nonfour_exclusion
desc: "Ordinary whole-conductor divisibility and a signed word-weighted cut exclude large boundary cycles with at most 64 labels different from four."
tags: []
sources: []
id: L12165
statement: |
  Let g=1004872583 and let a cyclic list of J nonnegative
  integers l_j admit positive integer boundaries N_j satisfying
  2^(36+l_j) N_(j+1)=3^(21+l_j) N_j+2^l_j g.
  Put t=21J+sum l_j and a=36J+sum l_j.
  If J>=2^43, at least 65 labels differ from four. Consequently every
  positive resonant ordinary source covered by L12164 has at least 65
  such labels. The proof uses the published additive bound of Matveev
  (2000), Corollary 2.3, p.1219, display (2.6) with its B-star clause,
  specialized over Q to a log 2-t log 3. No arbitrary-order or
  arbitrary physical-source exclusion is asserted.
status: proved
tier: 0
depends_on: [L12164]
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12165_sparse_nonfour_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/_proof|_proof]]: A signed zero-run conductor cut, its exact published logarithmic input, and the threshold excluding every sparse positive resonant survivor.

[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/_index|evidence/]]: Exact signed-source compositions, whole-conductor cuts, logarithmic specialization constants and the dense macro repair.

***

The [_proof.md](_proof.md) uses a long zero-forcing run to remove
a power of three from the signed source numerator. Ordinary integrality
then forces the full conductor to divide the remaining integer numerator.
A published logarithmic bound closes the size comparison at unbounded J.

**Dependency roles.**
[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/_index|L12164 places every positive resonant ordinary survivor above the explicit threshold]].
The general statement for $J\ge2^{43}$ needs no leastness or resonance.
[[../library/matveev_2000_linear_forms/_index|Matveev's published Corollary 2.3 supplies the additive logarithmic lower bound]].
Its exact specialization and reading scope are stated in the proof;
the external theorem is not re-proved by the local checker.

**Standing.** Author-recorded proof, tier 0. No independent review or
solution of the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The selection sketch distinguishes the full ordinary implication from these literal-template results]].

## How to verify

Read the proof, the cited source statement, and run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/main.py

The [evidence index](evidence/_index.md) distinguishes exact algebra
checks from the published premise. A changed-forcing ordinary boundary
control shows why the unit forcing cannot be cancelled without its hypothesis.
[[theory/g0_cycles/L12166_repeated_macro_conductor_obstruction/_index|A separate elementary commutator excludes one dense order family outside this sparsity condition]].

## Roadmap

The stated sparse-order exclusion is closed at author standing with its explicit published premise. Dense arbitrary orders remain open in the linked selection sketch.
