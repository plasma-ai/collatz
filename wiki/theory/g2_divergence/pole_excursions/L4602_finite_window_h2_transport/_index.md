---
name: theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport
title: "Finite ordinary windows suffice for H2 transport"
desc: "Finite ordinary windows suffice for H2 transport."
tags: []
sources: []
id: L4602
statement: |
  For T on positive integers put d_x(t)=v2(x_t+1) and
  D_x(t)=max_{s>=0}(3*d_x(t+s)-2*s). Let F be a fixed finite set of
  positive-slope rational affine maps. Choose integers K,R>=0 so that
  3^(K+1)*a_min>a_max and, when nonzero pole gaps delta=b+1-a occur,
  (3/2)^R*delta_min>delta_max; take R=0 if none occur. Put B=K+(K+1)*R.
  Suppose one actual pair x,y has exact affine transitions in F at every
  time t through t+N, x is pd at t with depth at most V, and an integer H
  satisfies (y_t+1)^3*27^H<=32^H. If
  N>=H+V+floor(2*(H+B)/3)+2*B+1, then D_y(t)<=3*V+8*B.
  Cofinal such windows with fixed F,V on one original pair transfer H2
  and, when x diverges, divergence to y. A globally finite positive affine
  companion also satisfies D_y(t)<=D_x(t+B)+6*B and transfers H2.
status: proved
tier: 0
lean: Collatz.L4602.claim
depends_on: [L4506]
created: 2026-10-26T21:36:42Z
updated: 2026-11-23T20:33:20Z
---

# Finite ordinary windows suffice for H2 transport

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_proof|_proof]]: Exact proof, controls and limitations of L4602.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The frontmatter
is the exact statement; the [argument](_proof.md) supplies its proof and
scope. The declaration named in the `lean:` field, `Collatz.L4602.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and no independent examination is claimed,
so the card stays author-recorded (tier 0). The Lean proof uses L4506's
envelope criterion.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts bounded depth envelopes into H2]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/_index|exact evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~
