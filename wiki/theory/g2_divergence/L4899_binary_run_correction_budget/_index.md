---
name: theory/g2_divergence/L4899_binary_run_correction_budget
title: "Bounded run corrections and the difference obstruction"
desc: "Switch gains have a bounded exact product, and no bounded integer correction repairs the smaller difference into a binary source."
tags: []
sources: []
id: L4899
statement: |
  Let qz_(k+1)=p z_k+R e_k with p=243,q=128,R=115,
  z_0>0 an ordinary integer, and e_k in {0,1}.
  At run starts t_j (t_0=0), put r_j=t_(j+1)-t_j,
  Y_j=z_(t_(j+1))+e_(t_j), delta_j=e_(t_(j+1))-e_(t_j).
  For every observed switch,
  Theta_J=prod_(j<J)(1+delta_j/Y_j)
  =(q/p)^t_J (z_(t_J)+e_(t_J))/(z_0+e_0).
  Theta_J lies in [1,1+1/z_0] if e_0=0 and
  in [z_0/(z_0+1),1] if e_0=1; the absolute logarithmic
  corrections sum to at most 1/(z_0*(p/q-1)).
  For an infinite aperiodic input, the ordinary difference
  W_k=z_(k+1)-z_k admits no bounded integer correction H_k
  such that W_k+H_k follows the same binary recurrence.
  If z_k=106 mod115, no bounded correction producing a binary
  recurrence can also put that difference in the same coset,
  even without aperiodicity.
status: proved
tier: 0
depends_on: [L4895]
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:23:11Z
---

# Bounded run corrections and the difference obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4899_binary_run_correction_budget/_proof|_proof]]: Switch gains have a bounded exact product, and no bounded integer correction repairs the smaller difference into a binary source.

***

**Standing.** Author-recorded, tier 0; no independent review or
formal verification is claimed. The [proof](_proof.md) gives the full
argument. Switch gains have a bounded exact product, and no bounded integer correction repairs the smaller difference into a binary source.

**Dependency role.**
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895 supplies the binary block convention and ordinary-source cylinder interface]].
The algebraic arguments are written
out here; no aperiodic exclusion premise is used.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/_index|The fixed-source research sketch]]
identifies the missing all-depth integrality step. This claim restricts a
specified proposed mechanism; it proves neither GE_bin nor L528.

## How to verify

Read the proof and run the shared exact evidence:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py

The evidence replays finite ordinary witnesses and exact rational
identities. The quantified conclusions rely on the written proof, not on
extending the finite tests.
