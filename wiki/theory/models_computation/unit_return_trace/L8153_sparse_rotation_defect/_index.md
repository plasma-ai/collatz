---
name: theory/models_computation/unit_return_trace/L8153_sparse_rotation_defect
title: "A sparse signed defect from finitely many mechanical edits"
desc: "A sparse signed defect from finitely many mechanical edits."
id: "L8153"
statement: "Let r>=2 and 0<b<r be integers with gcd(r,b)=1. Start with the primitive mechanical word a_j=1+floor((j+1)b/r)-floor(jb/r), and perform k adjacent exchanges of unequal letters, with r>2k+1. Let w be the resulting primitive word, A=sum w_j and D=2^A-3^r>0. There are explicit distinct cyclic cuts whose numerator difference S is a sum of at most 2k+1 terms, each of the form plus or minus 2^e*3^f with e,f>=0, and S!=0. A positive integral original-unit return for w would require D to divide S. For any exponent word containing a 1, the gcd of D with all rotation numerator differences equals gcd(D,C_w)."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A sparse signed defect from finitely many mechanical edits

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8153_sparse_rotation_defect/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let r>=2 and 0<b<r be integers with gcd(r,b)=1. Start with the primitive mechanical word a_j=1+floor((j+1)b/r)-floor(jb/r), and perform k adjacent exchanges of unequal letters, with r>2k+1. Let w be the resulting primitive word, A=sum w_j and D=2^A-3^r>0. There are explicit distinct cyclic cuts whose numerator difference S is a sum of at most 2k+1 terms, each of the form plus or minus 2^e*3^f with e,f>=0, and S!=0. A positive integral original-unit return for w would require D to divide S. For any exponent word containing a 1, the gcd of D with all rotation numerator differences equals gcd(D,C_w).

The construction exposes a short arithmetic expression. It supplies
neither a uniform bound preventing D from dividing that expression nor
a structural reduction of arbitrary words to bounded edit count.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
