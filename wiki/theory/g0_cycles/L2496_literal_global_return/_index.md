---
name: theory/g0_cycles/L2496_literal_global_return
desc: >-
  L2496: a coupled balanced return preserves ordinary integrality and every closure prime power, and must touch the whole cycle.
tags: []
sources: []
id: L2496
statement: >-
  Normalize a positive closed unit word as in L2495, with
  f_i=2^q_i, q_0=0, x_i=2^q_i*y_i and Mx=f. Suppose u is a
  nonnegative integral vector, f-Mu has entries 2^r_i with integers r_i>=0, and
  e'_i=epsilon_i+r_(i+1)-r_i>=1. Then y'_i=(x_i-u_i)/2^r_i
  is the positive closed literal-unit source of e', with the same K,E.
  If y is integral, so is y'. Writing N=D*y_0 and N'=D*y'_0,
  2^r_0*N'=N-D*u_0, so gcd(D,N')=gcd(D,N), including every
  prime power. A nontrivial return has u_i>=1 at every coordinate.
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2496_literal_global_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2496_literal_global_return/_proof|_proof]]: Argument and scope for L2496.

***

The [proof](_proof.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] provides the balanced
matrix and its positive inverse. Algebraic return validity does not
require that u be the odometer of a legal schedule. The two retained
examples have such schedules, checked independently of the identities.

A smaller maximum and minimum at least three are additional requirements
for a descent toward L526; they do not follow from x-u<=x. The
[[research/g0_cycles/shared_integer_values/balanced_returns/examples|eight-state example]] achieves both and a strict
neutral certificate. The seventeen-state return achieves the height
descent while increasing its neutral norm.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated coupled balanced-return identities are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a global return that preserves minimum at least three while strictly lowering the maximum on an arbitrary ordinary unit source in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
