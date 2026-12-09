---
name: theory/g1_tower/L3484_triangular_tail_value
title: Triangular tails exclude positive rational seeds after every finite prefix
desc: |
  Explicit Gaussian auxiliaries give unbounded primitive bounds for the
  triangular odd-run tape and all its finite-prefix splices, while keeping
  the original seed. This H1 family meets every finite parity cylinder.
tags: []
sources: []
id: L3484
statement: |
  Let z_0=1 0 11 0 111 0 ... and let u be any finite binary word. For the
  infinite parity tape u z_0, put f(q)=sum_k 2^k q^(o_k), where even
  letters are numbered from zero and o_k counts preceding odd letters.
  The 2-adic value alpha=-f(2/3) is not a positive rational number.
  There are integral pairs a_k,b_k>0 and precisions T_k with
  a_k alpha+b_k=0 mod 2^T_k and
  2^T_k gcd(a_k,b_k)_odd/(a_k+b_k) tending to infinity.
  The formal tape u z_0 satisfies H1. No automatic occurrence of such
  tails in arbitrary H1 words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Triangular tails exclude positive rational seeds after every finite prefix

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3484_triangular_tail_value/_proof|_proof]]: A Gaussian product yields a zero window and an exact first tail order.
Positive real polynomial evaluations and a quadratic precision surplus
contradict a fixed positive rational 2-adic seed.

***

The [proof](_proof.md) derives the auxiliaries without importing a value
theorem. Standing is author-recorded, tier 0; no independent review or Lean
proof is claimed. The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|exact checker verifies the polynomial windows, primitive content, prefix transport and multiplier-five comparison]].

The statement supplies a counterexample to the inference that meeting every
finite parity cylinder prevents a word-dependent cofinal certificate theorem.
It does not settle
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which allows arbitrary H1 tails]].
In particular a shallow-burst tail is not the triangular tail in this theorem.
No part of the strict Thue-Morse calibration is replaced by it.

The stated subclass exclusion is complete. The transfer to arbitrary H1 is
open and is not a premise of the argument.

**Verification record.** The complete statement and proof are author-recorded.
The Gaussian product, real polynomial bounds, exact dyadic order and finite
prefix transport are derived in the proof; no external value theorem is a
premise. Executable examples check the construction and both multiplier
comparisons. They do not replace the infinite argument or independently
verify it.

## Roadmap

The stated triangular-tail and finite-prefix-splice exclusion is closed at author standing (tier 0; no independent review or Lean formalization). Transferring unbounded primitive bounds to shallow-burst and arbitrary H1 tails toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
