---
name: theory/models_computation/L9602_complete_rotation_defect_gcd
title: "L9602: the exact gcd of all rotation defects"
desc: "Combining every rotated numerator difference, including maximal common-prefix and suffix cancellation, yields exactly the original source gcd."
id: L9602
statement: "Let w be a binary word containing both letters, with D=2^p-3^k>0, and let S_i be the numerators of all temporal rotations. Then gcd_{i<j}(S_i-S_j)=gcd(D,S_0). For each pair with distinct numerators, let a be the length of its longest common prefix and let V be its longest common suffix disjoint from that prefix; put b=number of ones in V. The middle defect delta_ij=(S_i-S_j)/(2^a3^b) is integral, and the gcd of all these defects is also gcd(D,S_0). The result does not assert a structural upper bound smaller than D for nonterminal unit-compatible words."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:47:16Z
---

# L9602: the exact gcd of all rotation defects

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9602_complete_rotation_defect_gcd/_proof|_proof]]: The two source branches identify the gcd of raw differences; coprimality with 6 makes common-flank cancellation preserve that gcd.

***

**Standing.** Author-recorded exact identity with the complete
[proof](_proof.md). It identifies the arithmetic supplied by all
these differences; it is not a universal obstruction to word methods.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/arithmetic_limits|source-forcing analysis]]
explains why the missing input is a structural bound or a constructed
return, not independent residue assumptions. The complementary
[[theory/models_computation/L9603_small_flank_rotation_defect/_index|small individual-defect assertion is refuted]]
by an explicit word with normalized minimum above 164.

## Verification

The proof is algebraic. The fixed checks, including a primitive source
with gcd 1015513 and a terminal repeated display with gcd 37, run from
the repository root with:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py

## Roadmap

The exact identity is complete. No strict upper bound on this gcd for
every nonterminal unit-compatible word is proved.
