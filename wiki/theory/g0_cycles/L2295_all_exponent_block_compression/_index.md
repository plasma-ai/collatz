---
name: theory/g0_cycles/L2295_all_exponent_block_compression
desc: "Every constant-exponent block compresses to an adjacent pair; two consecutive exponent-one rows repair annular balance over Z[1/6]."
tags: []
sources: []
id: "L2295"
statement: "For any literal rational affine path 2^a*x_(j+1)=q*x_j+c with fixed integer q,c and a>=1, every nonzero integer zero-sum combination of its states has two-prime norm at least that of x_1-x_0, and the adjacent pair attains the minimum when it is nonzero. For a cyclic word, replacing each state of each maximal constant-exponent block by its affine expression in the first two states preserves every zero-sum value over Z[1/2]. For a positive literal rational 3x+1 cycle with minimum above one and two consecutive exponent-one rows, every ordinary zero-sum value has an annular-kernel representative over Z[1/6] with the same value. Clearing only powers of two and three gives integer coefficients and preserves norm; primitive reduction cannot increase norm. Consequently the localized annular and ordinary zero-sum value ideals agree for these cycles. No assertion that every cycle contains two consecutive exponent-one rows is made."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2295_all_exponent_block_compression

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2295_all_exponent_block_compression/_proof|_proof]]: Every constant-exponent block compresses to an adjacent pair; two consecutive exponent-one rows repair annular balance over Z[1/6].

***

This removes the restriction to exponents one and two from the block
obstruction on the
[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|circuit selection route]].
It does not force a strict certificate across different blocks. The annular
lifting clause has the additional, essential consecutive-one hypothesis;
[[theory/g0_cycles/L2299_annular_content_gap/_index|a six-state cycle]]
shows that the two value ideals need not agree without it.

The result is author-recorded, tier 0; no independent review or Lean proof is claimed.

The full argument is in [_proof.md](_proof.md).

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py
```

The shared [[research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/_index|evidence page]] specifies each checked
clause, exact inputs and finite ranges. The replay is supplementary author
evidence; the proof supplies the stated quantifiers.

## Roadmap

The next input is a global strict-selection inequality across blocks. The consecutive-one correction supplies a valid annular representative, not that inequality.
