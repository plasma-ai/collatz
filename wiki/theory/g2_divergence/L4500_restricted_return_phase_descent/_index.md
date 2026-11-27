---
name: theory/g2_divergence/L4500_restricted_return_phase_descent
title: "Phase descent on two return alphabets"
desc: "Phase descent on two return alphabets."
tags: []
sources: []
id: L4500
statement: |
  Let T be the positive shortcut Collatz map. Let x_j=T^{k_j}(n), with
  k_0=0 and k_{j+1}=k_j+d_j+1, where the literal parity word from x_j
  is 1^{d_j}0. If all d_j are in {2,3}, the ordinary integer sources
  A_j=x_j+T(x_j)-T^4(x_j) and
  B_j=x_j+T(x_j)+T^2(x_j)-T^4(x_j)-T^5(x_j)
  satisfy 0<B_j<A_j<x_j and T^{d_j+1}(A_j)=A_{j+1},
  T^{d_j+1}(B_j)=B_{j+1}. Both output orbits diverge and have bounded
  depth v2(T^k(y)+1), hence H2. For a sequence of paired depth blocks
  32/23, at the start of each block B=(17A-33-12epsilon)/26,
  with epsilon=0 for 32 and 1 for 23, and A mod 26 respectively
  5 or 21. If instead all d_j are
  in {2,4}, C_j=x_j+T^2(x_j)-T^5(x_j) satisfies 0<C_j<x_j and
  T^{d_j+1}(C_j)=C_{j+1}; its orbit also diverges and has bounded depth.
  All conclusions are conditional on one ordinary positive integer n
  having the specified infinite literal return sequence.
status: proved
tier: 0
lean: Collatz.L4500.claim
depends_on: [L1012]
created: 2026-10-26T14:56:58Z
updated: 2026-11-23T20:33:20Z
---

# Phase descent on two return alphabets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4500_restricted_return_phase_descent/_proof|_proof]]: Exact argument and scope of L4500.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The declaration
named in the `lean:` field, `Collatz.L4500.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses [[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012]]'s Lean-backed bounded-depth implication.
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the statement and its proof have no other
independent examination, so the card stays author-recorded (tier 0). The exact
statement is in the frontmatter; the [proof](_proof.md) supplies its argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|The original-source descent sketch]] explains how this
result bears on L528 and states the remaining coverage gap. This claim does
not settle L528.

## Roadmap

The stated result is complete at author standing. Its restrictions and the
next mathematical obligation are given in the argument and the linked sketch.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared executable evidence and its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py
~~~
