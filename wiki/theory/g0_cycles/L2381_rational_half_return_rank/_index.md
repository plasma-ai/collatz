---
name: theory/g0_cycles/L2381_rational_half_return_rank
desc: "A rational-function intertwiner of the formal quadratic half return cannot shorten the odd period."
tags: []
sources: []
id: L2381
statement: |
  Let K,A be positive integers not both even, d=2^(A mod 2)*3^(K mod 2),
  E=Q(sqrt(d)), Lambda=3^(K/2)/2^(A/2), and C in E. Put
  F(s,t)=(Lambda*s+C,-Lambda*t+sigma(C)). If a nonconstant P in E(s,t)
  satisfies the rational-function identity P(F(s,t))=mu*P(s,t)+nu,
  where nu is in E and mu=3^k/2^a with positive integers k,a, then
  (k,a)=l*(K,A) for a positive integer l.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2381_rational_half_return_rank

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2381_rational_half_return_rank/_proof|_proof]]: A rational-function intertwiner of the formal quadratic half return cannot shorten the odd period. Argument and exact scope.

***

This is a formal identity on two independent variables. It does not cover
piecewise choices based on ordinary integrality, a particular source's
fixed-point relation, or a new literal word supplied by such a choice.
It extends the scope of the affine comparison in L1074 to rational functions,
without changing that formal-versus-arithmetic distinction.

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md).

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
