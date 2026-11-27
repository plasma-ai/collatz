---
name: theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange
desc: "Exact weighted junction charges and additive equal-clock exchanges separate integrality, minimum descent and paid support."
tags: []
sources: []
id: L9108
statement: |
  Concatenate nonempty arcs v_i of a positive integer T_(q,d) cycle,
  where q>=3 and d are odd, d is nonzero, and every arc exponent is
  positive. Let l_i,A_i be their lengths and exponent sums, let
  g_i=n_end(i)-n_start(i+1) with cyclic indices, B_i=sum_(j<=i) A_j,
  h_i=sum_(j>i) l_j, and D'=2^(sum A_i)-q^(sum l_i), assumed nonzero.
  If x' is the rational fixed start of the concatenated word w', then
  D'(x'-n_start(1))=sum_i 2^B_i q^h_i g_i=d C(w')-n_start(1)D'.
  The full conductor divides this charge exactly when every target
  state is an odd integer; they are positive exactly when d/D'>0.
  If D'>0 and all g_i<=0 with at least one strict inequality, every
  target state is below its corresponding source-arc state. In a
  permuted complete source partition the gaps sum to zero, so that
  sufficient criterion cannot yield strict descent. Disjoint block
  replacements preserving each block's length and exponent sum change
  the carry by the sum of their prefix/suffix weighted carry changes.
  Neither congruence nor descent alone implies paid target support.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T13:33:06Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange/_proof|_proof]]: Affine deviation composition, rotation integrality, mixed gaps and disjoint additive carry changes.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
gives the exact charge, rotation and exchange identities and a support
counterexample. No independent review or ordinary-cycle supplier is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/conductor_selection|selection account]]
uses these identities as conditional instruments, with support and endpoint
acceptance still required jointly.

## How to verify

Read the algebraic proof. The exact offset-59 witness is replayed by:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/main.py

See the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/_index|evidence scope]].
No finite census is needed for the general identities.

## Roadmap

The identities and the stated counterexample are proved at author standing.
Forcing the charge congruence together with support, matched occupation and
a smaller nontrivial ordinary minimum remains open.
