---
name: theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility
desc: |
  Repetition of one affine block forces a single shifted ordinary source to absorb all dyadic divisibility, except on the cycle branch.
tags: []
sources: []
id: L8867
statement: |
  Let A=3^E, B=2^N, E,N>=1 and T,M positive integers. If j>=1
  repetitions of f(m)=(Am+T)/B from M have integer banks, then
  B^j divides U=(A-B)M+T. If U is nonzero, jN<=log2|U|; if U=0,
  M=T/(B-A) is a positive fixed bank. If the block is an equal-clock
  positive unit-six path with individual K_i>=2 and C_i<2^K_i,
  then U>0 and jN<log2 M+log2(3)N+1. For any delta>0 and
  j>=1/delta, the repeated path consequently satisfies
  jN-log2 M-j sum_block log2 C_i-delta log2(2^(jN)m_j)<1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility/_proof|_proof]]: Conjugating one repeated affine map keeps a single integer source and separates its zero cycle branch.

***

**Standing.** Author-recorded proof, tier 0. This is a fixed-block
statement; arbitrary paths need not repeat a block. The U=0 branch
retains every positive fixed-bank cycle.

**How to verify.** Read the [integer divisibility proof](_proof.md) and
the [[theory/g1_tower/pointwise_slack/evidence/_index|exact repeated-block
and cycle checks]]. The [[research/spine_potential/pointwise_slack/joins|joining
analysis]] retains the coefficients introduced when the block changes.

## Roadmap

The stated source bound is complete at author standing. A paid analogue
for nonperiodic joins remains open.
