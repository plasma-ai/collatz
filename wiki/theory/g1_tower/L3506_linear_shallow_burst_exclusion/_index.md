---
name: theory/g1_tower/L3506_linear_shallow_burst_exclusion
title: Original-bank exclusion of linear shallow bursts
desc: Simultaneous auxiliaries for two compressed phases exclude a formal H1 tape with complete growing shallow bursts, including every fixed finite prefix.
tags: []
sources: []
id: L3506
statement: |
  No positive integer orbit of the shortcut Collatz map has parity word
  W=product_(s>=1)(1^(4s)0(10)^(2s)), or any finite parity prefix
  followed by W. The formal word W has depths tending to infinity along
  pd times. For its original bank series f, explicit integer polynomial
  sources A_k,B_k have degrees at most L_k=54k^2+30k+4 and exact
  residual order v2((A_k f-B_k)(2/3))=T_k=92k^2+61k+10.
  For each fixed b>=1 their literal costs b D_L_k(A_k)+D_L_k(B_k)
  are at most C_b 3^L_k with C_b independent of k, and A_k(2/3)
  and B_k(2/3) are both negative for all sufficiently large k.
  Each order is determined by the first 5k+1 complete cells,
  independently of every later continuation.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:17:05Z
updated: 2026-12-09T08:08:24Z
---

# Original-bank exclusion of linear shallow bursts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3506_linear_shallow_burst_exclusion/_proof|_proof]]: Two simultaneous phase cancellations have quadratic precision surplus after every source coefficient and fixed-prefix cost is charged.

***

The [proof](_proof.md) is author-recorded at tier 0, with exact
finite-prefix transport and both arithmetic controls. There is no
independent review or Lean proof, and this special-family result is not
a proof of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/_index|compressed-source argument]] uses this result as a supplier of
fully charged affine certificates. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits|nonuniform transfer]] remains open. The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/_index|portable evidence]] reconstructs the polynomials and tests their
orders, complete contents, literal norms and sign guards.

## Roadmap

The stated exclusion of the growing shallow-burst formal H1 family is closed at author standing (tier 0; no independent review or Lean formalization). Establishing nonuniform transfer to arbitrary H1 tapes in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits|the compressed-sources limits analysis]] remains open.
