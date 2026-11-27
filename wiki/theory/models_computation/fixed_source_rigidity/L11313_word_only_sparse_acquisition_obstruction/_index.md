---
name: theory/models_computation/fixed_source_rigidity/L11313_word_only_sparse_acquisition_obstruction
title: "L11313: word-only sparse contact acquisition fails eventually"
desc: "A summable counting estimate rules out eventual short supports for almost every binary word, without excluding any fixed positive ordinary source."
tags: []
sources: []
id: "L11313"
statement: "For almost every infinite binary word in the fair product measure, all sufficiently large k have the following property: the (2k+1)-by-k Hankel matrix H_(j,i)=e_(j+i), 0<=j<=2k, 0<=i<k, has no nonzero rational left-kernel row supported on at most floor(k/8) positions. In particular a word-only cofinal logarithmic-support supplier is false. This statement asserts no exclusion of a positive ordinary source; finite native lifts may have growing sources."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11313: word-only sparse contact acquisition fails eventually

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11313_word_only_sparse_acquisition_obstruction/_proof|_proof]]: Complete author argument, with the original-source and finite-scope limitations retained.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

A summable counting estimate rules out eventual short supports for almost every binary word, without excluding any fixed positive ordinary source.

Read [[theory/models_computation/fixed_source_rigidity/L11313_word_only_sparse_acquisition_obstruction/_proof|the complete argument]]. The
[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|source-sensitive acquisition sketch]] distinguishes
this proposition from the remaining original-source rigidity problem.

## Roadmap

The stated proposition is complete. Its finite controls are replayed by
the [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/_index|focused evidence]], whose finite scope
does not certify an unbounded acquisition statement. The general useful-row
supplier, uniform shifts and transfers to other orbit classes remain open.

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py
