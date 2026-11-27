---
name: theory/g0_cycles/L11690_clock_one_successor_supplier
desc: "The floor-qualified clock-one successor supplier has an exact no-half counterexample."
tags: []
sources: []
id: L11690
statement: |
  For every primitive binary positive-clock word w of odd length K>=1636, with A=sum a_i, D=2^A-3^K>0,
  rotated numerators C_i, and min(C_i/D)>=330750, there exist phases i,j,k and sigma in {-1,1} such
  that a_i=a_j=1 and core6(C_(i+1)+C_(j+1)-C_i-C_j+sigma C_k)<D. Here core6 strips only powers of two
  and three from the absolute nonzero integer, and phases may repeat.
status: refuted
tier: 0
depends_on: ["L11688"]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# theory/g0_cycles/L11690_clock_one_successor_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11690_clock_one_successor_supplier/_refutation|_refutation]]: The floor-qualified clock-one successor supplier has an exact no-half counterexample.

***

**Statement.** For every primitive binary positive-clock word w of odd length K>=1636, with A=sum a_i, D=2^A-3^K>0, rotated numerators C_i, and min(C_i/D)>=330750, there exist phases i,j,k and sigma in {-1,1} such that a_i=a_j=1 and core6(C_(i+1)+C_(j+1)-C_i-C_j+sigma C_k)<D. Here core6 strips only powers of two and three from the absolute nonzero integer, and phases may repeat.

**Standing.** Author-recorded refutation, tier 0. No independent review or Lean warrant is claimed.

The [refutation](_refutation.md) states the full argument and its scope.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|evidence account]] specifies the finite domains, exact arithmetic, dependencies and runtime. Computation does not establish the open ordinary-source supplier.

## Roadmap

The stated refutation has no remaining obligation at author standing.
The [[research/g0_cycles/nonaffine_words/source_selection/_index|whole-source sketch]] retains the strict ordinary-source selection and literal-descent gaps.

**Dependency roles.** [[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688 supplies the paid window threshold]] used to locate the counterexample outside that repeated-window test family.
