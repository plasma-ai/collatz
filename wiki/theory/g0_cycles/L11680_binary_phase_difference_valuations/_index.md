---
name: theory/g0_cycles/L11680_binary_phase_difference_valuations
desc: "For binary exponent cycles, common future and past words give exact 2-adic and 3-adic phase-difference valuations."
tags: []
sources: []
id: L11680
statement: |
  Let X_i be a primitive positive odd cycle of 2^(a_i)X_(i+1)=3X_i+d, with gcd(d,6)=1 and every a_i in {1,2}. For distinct phases i,j, let f be their maximal common following-word length, R_f its exponent sum, and p their maximal common preceding-word length. Then v2(X_i-X_j)=R_f+1 and v3(X_i-X_j)=p, with no sign restriction on d.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:52:53Z
---

# theory/g0_cycles/L11680_binary_phase_difference_valuations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11680_binary_phase_difference_valuations/_proof|_proof]]: For binary exponent cycles, common future and past words give exact 2-adic and 3-adic phase-difference valuations.

***

**Statement.** Let X_i be a primitive positive odd cycle of 2^(a_i)X_(i+1)=3X_i+d, with gcd(d,6)=1 and every a_i in {1,2}. For distinct phases i,j, let f be their maximal common following-word length, R_f its exponent sum, and p their maximal common preceding-word length. Then v2(X_i-X_j)=R_f+1 and v3(X_i-X_j)=p, with no sign restriction on d.

**Standing.** Author-recorded proved statement, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) is local and exact. It determines the arithmetic
factors; it supplies no real upper bound on the same phase difference.
The backward equality is specific to the two different residues of exponents
1 and 2 modulo 2.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
