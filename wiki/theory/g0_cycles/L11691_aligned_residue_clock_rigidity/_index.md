---
name: theory/g0_cycles/L11691_aligned_residue_clock_rigidity
desc: "Aligned congruent closed records with small clock differences must coincide."
tags: []
sources: []
id: L11691
statement: |
  Let m be 3 or 5 and c be 1 or -1. Suppose two phase-aligned closed length-K rational records satisfy
  2^a_i r_(i+1)=m r_i+c and 2^b_i y_(i+1)=m y_i+c, with positive clocks and denominators prime to m.
  If r_i=y_i modulo m^p for every i, p>=1, and |a_i-b_i|<(m-1)m^(p-1) for every i, then a_i=b_i and
  r_i=y_i for all i. Congruence is interpreted in rational numbers with denominator prime to m.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# theory/g0_cycles/L11691_aligned_residue_clock_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11691_aligned_residue_clock_rigidity/_proof|_proof]]: Aligned congruent closed records with small clock differences must coincide.

***

**Statement.** Let m be 3 or 5 and c be 1 or -1. Suppose two phase-aligned closed length-K rational records satisfy 2^a_i r_(i+1)=m r_i+c and 2^b_i y_(i+1)=m y_i+c, with positive clocks and denominators prime to m. If r_i=y_i modulo m^p for every i, p>=1, and |a_i-b_i|<(m-1)m^(p-1) for every i, then a_i=b_i and r_i=y_i for all i. Congruence is interpreted in rational numbers with denominator prime to m.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) states the full argument and its scope.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|evidence account]] specifies the finite domains, exact arithmetic, dependencies and runtime. Computation does not establish the open ordinary-source supplier.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/nonaffine_words/source_selection/_index|whole-source sketch]] retains the strict ordinary-source selection and literal-descent gaps.
