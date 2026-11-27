---
name: theory/g0_cycles/L2938_exact_ternary_dual_budget
desc: "An exact equivalence between a positive integer cycle with prescribed counts and a rational opposite-sign return, independent of the auxiliary endpoint."
tags: []
sources: []
id: L2938
statement: |
  Let K,A be positive integers with Delta=2^A-3^K>0, and let y be a
  positive odd integer. For each positive odd integer alpha put
  z_alpha=(2^A alpha+Delta y)/3^K. Then the accelerated positive
  3x+1 orbit returns from y to y after K odd steps with total division
  count A if and only if, for some positive odd alpha, the native
  rational 3x-1 orbit from z_alpha stays positive for K steps, has
  total division count A and ends at alpha. This is also equivalent
  to that opposite-sign condition holding for every positive odd
  alpha. Here native rational steps divide by the exact 2-adic
  valuation on odd rationals with odd denominator. If a positive
  integer K-step path has total A and endpoint y_K, its same-word
  opposite-sign path ends at alpha+y-y_K and is a positive native
  path exactly when alpha>y_K-y. In particular alpha=1 and a
  positive terminal beta give y_K=y+1-beta<=y; closure requires beta=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# theory/g0_cycles/L2938_exact_ternary_dual_budget

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2938_exact_ternary_dual_budget/_proof|_proof]]: The shared-word sum identity, exact valuations and backward positive reconstruction for the dual budget equivalence.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
exact affine and valuation argument. No independent review is claimed.

The auxiliary endpoint can ensure positivity but cannot turn a nonzero
endpoint defect into a cycle. This separates two obligations in the
[[research/g0_cycles/ordinary_cycle_surgery/dual_returns|ordinary
closed-return construction]]. The same page retains open integer paths
which meet strong count and minimum guards without closing.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/ordinary_cycle_surgery/evidence/main.py`.
That exact finite replay checks the retained controls and rational bridge
instances; the displayed algebra, not the finite test, proves the theorem.

## Roadmap

The equivalence is complete at author standing. Constructing a smaller
ordinary closed return from an arbitrary countercycle remains open.
