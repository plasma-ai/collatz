---
name: theory/models_computation/L9684_integer_offset_block_descent
title: "L9684: integer offset block descent"
desc: "Ten exact native block replacements at offset three, with integer cylinder bounds and strict complete-height descent under cyclic coverage."
tags: []
sources: []
id: L9684
statement: "Let a positive ordinary nonterminal 3x+1 cycle have n odd steps, total halving exponent E<2n, and a cyclic exponent word tiled by the blocks (2), (3,2), (1,2,2), (1,3,1), (1,1,1,4), (1,1,3,3,1), (1,1,5,2), (3,1,3,3,1), (1,2,3,1,2,1,1), (1,3,2,1,2,1,1). At every block cut replace x by u=(x+3)/2^v2(x+3), and replace the block by the unique positive word specified in the proof's table. These words form a positive ordinary nonterminal native cycle with the same n and E and strictly smaller maximum of all unhalved productions 3x+1. In particular, for B=(1,3,1) and G=(1,2,3,1,2,1,1), a cyclic B/G cover is replaced by B->(1,2,2) and G->(1,1,2,2,1,2,2). Thus a globally least-whole-height nonterminal ordinary cycle cannot have any of these covers. No coverage of arbitrary source words or closure of the target language under another replacement is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# L9684: integer offset block descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9684_integer_offset_block_descent/_proof|_proof]]: Positive word peeling, exact integer cylinders, the ten offset-three rows, and cyclic whole-height assembly.

***

The conclusion is a conditional cycle constructor. It is not an exclusion of
every cycle in the source language: the smaller cycle can have a different
word. The implication excludes the covered language from a *globally*
least-height hypothetical countercycle.

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L9684_integer_offset_block_descent/_proof|proof includes native realization and every intermediate charge]].
There is no independent or formal verification.

Ordinary integrality is essential. It makes the cut labels integers and turns
an exact residue class into a real lower bound for each source input. A
[[research/models_computation/native_offset_descent/repairs|rational counterexample to removing this hypothesis]]
has all labels above one but increases the whole maximum.

## Verification

Run the exact row, affine-envelope and native-trajectory checks:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

The
[[research/models_computation/native_offset_descent/evidence/_index|evidence description]]
distinguishes all-half-line affine certificates from finite integer replays.

## Roadmap

The conditional constructor has no remaining author-proof obligation.
[[research/models_computation/native_offset_descent/_index|Universal source coverage]]
and repeated descent outside the covered language remain open.
