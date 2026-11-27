---
name: theory/g0_cycles/L11692_mean_forcing_ordinary_implication
desc: "Bounded odd forcing with mean one does not restore pointwise forcing one."
tags: []
sources: []
id: L11692
statement: |
  Every cyclic record of K>=1636 distinct positive odd integers u_i with min u_i>=330750, binary
  clocks a_i in {1,2}, 2^(sum a_i)>3^K, and odd integers s_i satisfying 3u_i+s_i=2^a_i u_(i+1), sum
  s_i=K and |s_i-1|<3(2^a_i+3), has s_i=1 at every phase. Individual s_i are allowed to be negative.
status: refuted
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# theory/g0_cycles/L11692_mean_forcing_ordinary_implication

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11692_mean_forcing_ordinary_implication/_refutation|_refutation]]: Bounded odd forcing with mean one does not restore pointwise forcing one.

***

**Statement.** Every cyclic record of K>=1636 distinct positive odd integers u_i with min u_i>=330750, binary clocks a_i in {1,2}, 2^(sum a_i)>3^K, and odd integers s_i satisfying 3u_i+s_i=2^a_i u_(i+1), sum s_i=K and |s_i-1|<3(2^a_i+3), has s_i=1 at every phase. Individual s_i are allowed to be negative.

**Standing.** Author-recorded refutation, tier 0. No independent review or Lean warrant is claimed.

The [refutation](_refutation.md) states the full argument and its scope.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|evidence account]] specifies the finite domains, exact arithmetic, dependencies and runtime. Computation does not establish the open ordinary-source supplier.

## Roadmap

The stated refutation has no remaining obligation at author standing.
The [[research/g0_cycles/nonaffine_words/source_selection/_index|whole-source sketch]] retains the strict ordinary-source selection and literal-descent gaps.
