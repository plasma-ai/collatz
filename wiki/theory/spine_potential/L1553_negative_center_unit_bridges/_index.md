---
name: theory/spine_potential/L1553_negative_center_unit_bridges
desc: Exact affine center identities give positive unit predecessor gains on full binary cylinders, with regular, later-endpoint and same-cycle families.
tags: []
sources: []
id: L1553
statement: |
  Let F_0(x)=x/2, F_1(x)=(3x+1)/2, F_w mean chronological composition,
  and A_w=3^(number of ones in w)/2^|w|. Put U=110. Suppose finite
  words R,Q satisfy F_R(-5)=F_Q(-1). Put L=|R|, M=|Q|,
  c=#1(R)-#1(Q), D=j+L-c-M, and let j>=0 be an integer with
  2j+c>=1 and D>=1.
  For every positive integer n whose literal parity word is U^j R,
  m'=3(n+5)/2^(D+1)-1 is a positive integer congruent to 2 modulo 3,
  with literal word 1^(2j+c-1)Q to the same endpoint and relative
  clock 2^(D+1)/3>1. In particular the theorem applies to
  R=(10)^3(110)^2 101, Q=01011000100100 for j>=8, and to
  R=00000101, Q=00111100 for j>=32; their original words have all
  prefix clocks at least one. In addition, for every j>=2 and every
  positive literal source of U^j000001, m'=3(n+5)/16-7 is a positive
  unit source of the word obtained by deleting the first letter of
  U^(j-1)000111, to the same endpoint with relative clock 16/3.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T04:03:00Z
updated: 2026-10-27T04:13:59Z
---

# theory/spine_potential/L1553_negative_center_unit_bridges

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1553_negative_center_unit_bridges/_proof|_proof]]: Affine identities, integrality and explicit ordinary families prove the whole-cylinder unit bridges; fixed-tail failure has two exact repairs.

***

The [proof](_proof.md) is complete at author standing. The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|source-selection argument]] places the result in its whole-conjecture sketch and states the remaining gap.

## Verification

Author-recorded, tier 0. No independent examination or proof-tier promotion is claimed. The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/_index|standalone evidence]] reconstructs the exact finite certificates, ordinary realizers and controls. The written argument supplies every infinite quantifier; a finite replay does not establish convergence.

## Roadmap

The stated result is closed at author standing. A gain on some endpoint of every fixed ordinary source remains open; cycle exclusion is separate.
