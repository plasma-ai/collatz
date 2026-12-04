---
name: theory/models_computation/L9595_native_affine_block_descent
title: "L9595: native affine descent for three block families"
desc: "Dyadic affine block maps preserve the full source divisor and every native parity while lowering the complete maximum on explicit cyclic source languages."
id: L9595
statement: "Put U=110111011101. Let a positive ordinary 3x+s shortcut cycle, with positive odd s, have cyclic word w=product_j U0^e_j with e_j in {0,2,3}. Replace these blocks respectively by 101110111011, 10111010110101, and 101110101001110. The resulting word v is a positive native cycle at the same offset, with anchor map Y=(59X+39s)/32 and unchanged type (p,k). If N is the largest source block anchor, its complete maximum drops from (6561N+10181s)/1024 to (4779N+6455s)/1024. Writing D=2^p-3^k, the full numerators satisfy 32S_v=59S_w+39D. The map (59X+39s)/32 has a literal target of length 12+e and odd count 9 exactly for e in {0,2,3}. Two further conditional unit-offset native descents hold: for tails {1,3}, use H(X)=(4345X-1155)/2048 and blocks 1001110111011, 101110011011100; for tails {2,4}, use H(X)=(3769X+2109)/2048 and blocks 10111010101110, 1010110011101010. Every target phase in these two families lies strictly below the source block peak. Each unit-offset output is nonterminal; displaying v twice increases length while preserving the maximum and paying the full doubled divisor. No assertion is made that an arbitrary hypothetical unit cycle belongs to one of these languages."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:56:09Z
---

# L9595: native affine descent for three block families

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9595_native_affine_block_descent/_proof|_proof]]: A common prefix congruence makes the affine anchor maps native; closed-source bounds and finite affine phase comparisons pay the complete maximum.

***

**Standing.** Author-recorded conditional construction, with its complete
[proof](_proof.md). It uses literal source integrality, with no odd-prime
guard or external cycle-size premise. It does not prove L526.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/_index|source-dependent compiler sketch]]
explains how two finite block sets produce the maps. The exact open
step is coverage of an arbitrary hypothetical unit source, not a missing
integrality or phase-height argument for these stated families.

## Verification

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/main.py

The evidence reconstructs every literal phase, the affine inequalities,
the full numerator identities, the exact language cutoff, and native
offset examples that defeat the preceding odd-prime guards. These
examples are not transferred to offset 1 by division.

## Roadmap

- [x] Dyadic native arithmetic and full-modulus identity.
- [x] Every phase cap, exact main-family maxima, and unit nonterminality.
- [x] Exact fixed-map tail limit and two tested repairs.
- [ ] Prove source coverage or produce a different complete-source compiler.
