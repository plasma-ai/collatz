---
name: theory/g0_cycles/L2013_nested_exchange_conductor_bound
desc: "At a fixed pair of equal-total blocks, repeated commutator coupling has bounded depth under forcing-one sum integrality."
tags: []
sources: []
id: L2013
statement: |
  Let X,Y be distinct positive words of common length n>=1 and total
  a>=1, with x=2^a>y=3^n and d=rho(Y)-rho(X) nonzero.
  Set A_0=X, B_0=Y and A_(j+1)=A_j B_j, B_(j+1)=B_j A_j.
  For m>=1 put L=2^m+1 and D_j=x^(2^j)-y^(2^j). Then
  rho(B_m)-rho(A_m)=(-1)^m d product_(0<=j<m) D_j, and
  gcd(x^L-y^L, product_(0<=j<m) D_j) <= (x-y)L.
  If both appended words A_m X and B_m X satisfy
  x^L-y^L | (2^H+1)rho(word) for some H>=1, then
  3^(n(L-1)) < (2^H+1)abs(d).
  At positive odd forcing k the same conclusion has an additional
  factor k on the right. If X,Y also have identical odd-reversal
  twisted maps, the appended words preserve that map and odd
  reversal parity, but the bound still applies to their sum conductor.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2013_nested_exchange_conductor_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2013_nested_exchange_conductor_bound/_proof|_proof]]: Equal-total numerator differences accumulate factors, but their gcd with an odd total power stays small.

***

This is a barrier for a specified repair, not for every coupled operation.
Its full-conductor bound has no profile assumption or imported logarithm
estimate. It limits repeated nesting at fixed base words; varying the base
or choosing a different middle word remains a separate question.

**Standing.** Author-recorded, tier 0. No independent review or whole-target
exclusion is asserted.

**How to verify.** Read the [proof](_proof.md), then run the command at
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|the shared evidence entry point]].
The fixed large parameters are checked by exact integer and rational
arithmetic; no enormous source word is expanded.

## Roadmap

The stated result is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming argument]] retains the missing implication
for general forcing-one sources.
