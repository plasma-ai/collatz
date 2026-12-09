---
name: theory/g0_cycles/L2501_three_swap_neutral_bound
desc: >-
  L2501: three disjoint adjacent swaps need not give a neutral norm core smaller than the closure modulus.
tags: []
sources: []
id: L2501
statement: >-
  Let epsilon_i=ceil(E(i+1)/K)-ceil(Ei/K), with gcd(K,E)=1,
  and let e be obtained by swapping three disjoint adjacent pairs
  of epsilon. If e is primitive and its closed unit source has every
  value at least three, then core Res(X^K-2^E,P_e)<D=2^E-3^K.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2501_three_swap_neutral_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2501_three_swap_neutral_bound/_refutation|_refutation]]: Argument and scope for L2501.

***

The counts are K=len(e), E=sum(e), and
P_e(X)=sum_(i<K) 2^S_i*X^(K-1-i), with S_i the prefix sum.
Core removes factors two and three from the absolute resultant,
with core(0)=0. Closed unit values satisfy 2^e_i*y_(i+1)=3*y_i+1
cyclically. Pair positions in the counterexample are zero-based.

The [refutation](_refutation.md) gives the argument.

This is a refutation of the three-defect size shortcut. It
does not settle a separate two-defect estimate.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated refutation of the three-swap neutral-norm shortcut is closed at author standing (tier 0; no independent review or Lean formalization). Resolving two-defect or forcing-sensitive bounds in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
