---
name: theory/g0_cycles/L2633_complementary_denominator_descent
desc: "Full complementary cancellation does not force a smaller nonfixed original rank, even for a least changed-forcing cycle."
tags: []
sources: []
id: L2633
statement: |
  For every prime p and positive integers t,a with 3^t<2^a<4^t,
  let e be a primitive positive rational 3x+1 cycle word of counts
  (pt,pa), with reduced denominator q dividing 2^a-3^t. Then the
  positive integer 3x+q map has a cycle other than its fixed point q
  whose rank (primitive odd period, maximum) is strictly below that
  of the integer cycle obtained by multiplying the source by q.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2633_complementary_denominator_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2633_complementary_denominator_descent/_refutation|_refutation]]: Full complementary cancellation does not force a smaller nonfixed original rank, even for a least changed-forcing cycle. Argument and scope.

***

This refutes a rational/changed-forcing extension of the supplier, not L526 or an ordinary-source-only implication.

**Standing.** Author-recorded refutation, tier 0.
No independent examination or Lean warrant is claimed.

**Verification.** Read [_refutation.md](_refutation.md). The
[[research/g0_cycles/trace_integrality/evidence/_index|shared evidence specifies the exact finite checks and inputs]].
Run `uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py` from the repository root.
The written argument, not its finite checks, carries any universal quantifier.

## Roadmap

The stated counterexample is complete at author standing.
The [[research/g0_cycles/trace_integrality/_index|ordinary-source descent sketch]] still needs a
nontrivial literal integer target of smaller original rank.
