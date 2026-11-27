---
name: theory/g0_cycles/L2634_free_closing_window
desc: "A proper source window with a free closing exponent has an exact finite source-valued return criterion, without a density restriction."
tags: []
sources: []
id: L2634
statement: |
  Let x be a positive integer 3x+b cycle with odd b>0 and primitive
  exponent word e of length K. Fix a phase j and 1<=t<K. Let P be
  the t-1 source exponents starting at j and S=sum(P). The carry
  r=rho_(P,k)(3) is independent of the positive closing exponent k.
  The word (P,k) gives a positive literal integer 3x+b cycle iff
  Delta'=2^(S+k)-3^t is positive and divides b*r. All such k satisfy
  2^(S+k)<=3^t+b*r, and divisibility is equivalent to Delta' dividing
  2^e_(j+t-1)*x_(j+t)-2^k*x_j. Every admitted nonfixed target has
  primitive odd period at most t<K; equal source and target densities
  are not required.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2634_free_closing_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2634_free_closing_window/_proof|_proof]]: A proper source window with a free closing exponent has an exact finite source-valued return criterion, without a density restriction. Argument and scope.

***

The literal closing-divisor test is a source-conditioned construction. Its ordinary-source existence step remains open.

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
