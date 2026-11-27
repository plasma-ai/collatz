---
name: theory/g0_cycles/L11689_conditional_narrow_strip_tail
desc: "An explicit narrow-strip exclusion conditional on the stated logarithmic lower bound."
tags: []
sources: []
id: L11689
statement: |
  No positive primitive ordinary 3x+1 cycle can simultaneously satisfy K>=2^7672, Omega<11/10, and
  Lambda>=A^(-133/10), where A is its total positive clock, Lambda=A log 2-K log 3, and
  Omega=range_(0<=i<K)(i log2(3)-P_i)+Lambda/log 2, with P_i=sum_(j<i) a_j. The logarithmic inequality
  is an explicit hypothesis, not a theorem established here.
status: proved
tier: 0
depends_on: ["L11688"]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# theory/g0_cycles/L11689_conditional_narrow_strip_tail

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11689_conditional_narrow_strip_tail/_proof|_proof]]: An explicit narrow-strip exclusion conditional on the stated logarithmic lower bound.

***

**Statement.** No positive primitive ordinary 3x+1 cycle can simultaneously satisfy K>=2^7672, Omega<11/10, and Lambda>=A^(-133/10), where A is its total positive clock, Lambda=A log 2-K log 3, and Omega=range_(0<=i<K)(i log2(3)-P_i)+Lambda/log 2, with P_i=sum_(j<i) a_j. The logarithmic inequality is an explicit hypothesis, not a theorem established here.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) states the full argument and its scope.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|evidence account]] specifies the finite domains, exact arithmetic, dependencies and runtime. Computation does not establish the open ordinary-source supplier.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/nonaffine_words/source_selection/_index|whole-source sketch]] retains the strict ordinary-source selection and literal-descent gaps.

**Dependency roles.** [[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688 supplies the window-injectivity and height estimates]] for the conditional strip exclusion.
