---
name: theory/g0_cycles/L2635_single_word_twisted_exclusion
desc: "A single positive exponent word cannot cancel its anti-return determinant; distinct block differences are outside that exclusion."
tags: []
sources: []
id: L2635
statement: |
  For every positive exponent word V of length t and sum a,
  2^a+3^t does not divide rho_V(3). If a<=2t and p>=3, then
  rho_V(3) is strictly smaller than
  sum_(s=0)^(p-1) 2^(as)*3^((p-1-s)t).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2635_single_word_twisted_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2635_single_word_twisted_exclusion/_proof|_proof]]: A single positive exponent word cannot cancel its anti-return determinant; distinct block differences are outside that exclusion. Argument and scope.

***

Order excludes a single twisted carry. It does not exclude signed block differences or their simultaneous trace condition.

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/evidence/_index|shared evidence specifies the exact finite checks and inputs]].
Run `uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py` from the repository root.
The written argument, not its finite checks, carries any universal quantifier.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/trace_integrality/_index|ordinary-source descent sketch]] still needs a
nontrivial literal integer target of smaller original rank.
