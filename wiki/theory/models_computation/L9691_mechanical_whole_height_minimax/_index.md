---
name: theory/models_computation/L9691_mechanical_whole_height_minimax
title: "L9691: mechanical words minimize the whole rational height"
desc: "At every positive cycle type the upper mechanical necklace uniquely minimizes the whole maximum, unchanged under any multiplication of the type."
tags: []
sources: []
id: L9691
statement: "Let n>=1, E>=n and D=2^E-3^n>0. For a positive exponent word w of length n and sum E, let N_w=sum_(0<=j<n) 3^(n-1-j)2^(A_j), where A_j is its j-letter prefix sum, and take its positive rational native cycle with initial label N_w/D. Put b_j=ceil((j+1)E/n)-ceil(jE/n). The minimum of the whole maximum max_i(3x_i+1) over these words is (3N_b+D)/D, attained exactly by the rotations of b. For every integer p>=1 the minimum for type (pn,pE) is the same. Hence no transformation to a positive rational cycle of a multiplied type can strictly lower the whole height of b."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-11-26T21:53:56Z
---

# L9691: mechanical words minimize the whole rational height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9691_mechanical_whole_height_minimax/_proof|_proof]]: A minimum-prefix rotation, strict numerator comparison, and repetition give the all-type minimax theorem.

***

The [_proof.md](_proof.md) argument chooses a minimum of the centered
prefix-sum path. It includes nonprimitive types and unbounded period
multipliers. The obstruction applies to rational height certificates;
it does not exclude a selector that uses actual ordinary integrality.

For slopes in [1,2],
[[theory/g0_cycles/L375_c1_kernel/_index|L375 separately excludes nonterminal ordinary mechanical cycles]].
That arithmetic result is context, not an input to the minimax proof.
No claim of priority over high-cycle results is made.

**Standing.** Author-recorded tier 0, without independent or formal
verification. The proof is all-parameter; the evidence is a finite check.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence checks all positive words in a stated small type range]],
including the equality cases and repetition identity.

## Roadmap

The stated minimax theorem has no remaining author-proof obligation.
The [[research/models_computation/native_offset_descent/inverse_covers/_index|ordinary-source selector]]
remains open and cannot be inferred from this rational obstruction.
