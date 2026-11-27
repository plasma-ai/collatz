---
name: theory/g0_cycles/L2585_repeated_equal_gain_blocks
desc: 'L2585: two distinct equal-gain exponent blocks, each repeated at least twice, have no integer fixed point at unit absolute offset.'
tags: []
sources: []
id: L2585
statement: >-
  Let A,B be distinct words of positive integers of the same length l
  and the same sum e, and let r>=2 and c in {-1,1}. The affine map
  obtained by composing the rows x_next=(3x+c)/2^a along the word
  A^r B^r has no integer fixed point.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2585_repeated_equal_gain_blocks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2585_repeated_equal_gain_blocks/_proof|_proof]]: Carry injectivity and a strict size bound contradict the divisibility forced by a repeated-pair fixed point.

***

The [proof](_proof.md) isolates the factor 2^(er)+3^(lr) and a
smaller nonzero difference of literal carries. No logarithm estimate,
classification of zero rectangles, or positivity of the fixed point
is required.

**Verification record.** Complete author-recorded proof, tier 0;
no independent review or formalization. The shared checker tests all
distinct binary block pairs of equal sums, 2<=l<=8 and r=2,3,4,
including both signs of the denominator algebra. Run from the root:
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
The finite tests support the algebra; the proof supplies its generality.

## Roadmap

The stated family is excluded. Its use and the failure of a universal
zero classification are in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression|block
compression argument]].
