---
name: theory/g2_divergence/L4506_depth_envelope_h2_transfer
title: "A depth-envelope criterion for H2 transfer"
desc: "A depth-envelope criterion for H2 transfer."
tags: []
sources: []
id: L4506
statement: |
  For an actual positive shortcut Collatz orbit x_k, let d_k=v2(x_k+1)
  and D_k=max_{s>=0}(3d_{k+s}-2s). The maximum exists and is finite.
  With k called pd when 3d_{k+s}-2s<=3d_k for every s>=0, H2
  (cofinal pd times of bounded depth) is equivalent to liminf D_k<infinity.
  Consequently, for two actual positive shortcut orbits x,y, if x is H2
  and d_y(k)<=d_x(k)+C for all sufficiently large k and a fixed C,
  then y is H2.
status: proved
tier: 0
lean: Collatz.L4506.claim
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-11-06T20:43:05Z
---

# A depth-envelope criterion for H2 transfer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_proof|_proof]]: Exact argument and scope of L4506.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The exact
statement is in the frontmatter; the [proof](_proof.md) supplies its argument.
The declaration named in the `lean:` field, `Collatz.L4506.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and no independent examination is claimed, so the card stays author-recorded
(tier 0).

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
