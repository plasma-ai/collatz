---
name: theory/g0_cycles/L2064_constant_height_fixed_winding_divisor
desc: "A fixed odd return with repeated normal windings has an ordinary-sum divisor bounded independently of the winding count."
tags: []
sources: []
id: L2064
statement: |
  Use H>=1, positive odd d, B=2^H, c=B-1, h=B+1 and the exact difference
  graph of L2063. Fix an odd integer vertex u, a nonempty normal closed word
  C at u with gain alpha=n/q, n=3^length(C), q=2^total(C), and a fixed
  closed word P at u with odd reversal parity. Let P's unsigned sum map be
  sigma -> (N sigma+R)/Q, N=3^length(P), Q=2^total(P), R=d rho(P)>0.
  For m>=0 put D_m=Q q^m-N n^m and A_0=cR+(Q-N)u. Every positive closed
  ordinary source for C^m P has D_m>0 and c sigma_m+u=A_0 q^m/D_m.
  Its ordinary integrality implies D_m divides h A_0. If A_0<=0 there is
  no positive source with X>Y. Otherwise these conditions leave only finitely
  many m. No uniform bound is asserted when the remaining return P varies.
status: proved
tier: 0
depends_on: [L2063]
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# theory/g0_cycles/L2064_constant_height_fixed_winding_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_proof|_proof]]: Proof of L2064: A fixed odd return with repeated normal windings has an ordinary-sum divisor bounded independently of the winding count.

***

The [proof](_proof.md)
establishes the stated conclusion.

[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063 supplies the positive coupled coordinate used in the divisibility argument]].

**Verification.** Author-recorded, tier 0. No independent adversarial review
or formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|shared exact evidence]] states the finite checks,
their inputs and limitations. It does not certify an arbitrary-height exclusion.

## Roadmap

The statement is proved under its stated hypotheses.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum research sketch]] states the missing global
inputs for constant-height ordinary-source exclusion. Neither that supplier
nor a whole cycle pillar is proved here.
