---
name: theory/g0_cycles/L11647_plus_linked_native_minimum
desc: "A plus-linked native period minimum refutes an unguarded useful-return supplier."
tags: []
sources: []
id: L11647
statement: |
  For T_191(x)=oddpart(3x+191) on positive odd integers, the only cycles of actual primitive odd period at most 24 are the fixed point 191 and the cycle of minimum 47, maximum 1519 and exponent word (2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4). This word has reduced unit conductor 191 and an original equal-count half cut with 2^23+3^12 dividing the difference of the half carries. It is therefore a least non-distinguished native cycle in lexicographic rank (primitive odd period, maximum), despite this plus linkage and clock ratio 46/24<2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:45:29Z
---

# theory/g0_cycles/L11647_plus_linked_native_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11647_plus_linked_native_minimum/_proof|_proof]]: Exact minimum bound, complete native enumeration and half-linkage witness.

***

**Statement.** For T_191(x)=oddpart(3x+191) on positive odd integers, the only cycles of actual primitive odd period at most 24 are the fixed point 191 and the cycle of minimum 47, maximum 1519 and exponent word (2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4). This word has reduced unit conductor 191 and an original equal-count half cut with 2^23+3^12 dividing the difference of the half carries. It is therefore a least non-distinguished native cycle in lexicographic rank (primitive odd period, maximum), despite this plus linkage and clock ratio 46/24<2.

**Standing.** Author-recorded finite computational proof, tier 0. The
[_proof.md](_proof.md) gives the complete minimum bound and exact enumeration.
No independent review or formal verification is claimed.

**Scope.** Only x=191 is called distinguished. The source minimum is
47<3*191, so this is no counterexample to a supplier restricted to
minimum at least 3d. It is also not an ordinary unit-forcing source.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_admission/evidence/main.py`.
The finite classification is reconstructed using unbounded integers.

The [[research/g0_cycles/nonaffine_words/source_admission/_index|source-admission sketch]]
uses this example to separate the false unguarded supplier from the open
ordinary and guarded native statements. The
[[theory/g0_cycles/_index|cycle chapter]] supplies the broader cycle-exclusion setting.

## Roadmap

The stated finite classification is complete at author standing. The
linked research retains the guarded source-coverage question.
