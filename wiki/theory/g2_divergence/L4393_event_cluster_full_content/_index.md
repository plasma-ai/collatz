---
name: theory/g2_divergence/L4393_event_cluster_full_content
title: "Finite event clusters have one complete primitive direction"
desc: "A zero-sum completion supported on one common boundary cluster has only its boundary primitive direction; the full content removes every scalar gain."
tags: []
sources: []
id: L4393
statement: |
  Use the finite-horizon notation of L4387. At an event t put
  k_t^ev=3^J_t-r_t, q_t=u_t+1, and
  C_t=(3^(O(t)-J_t),(E_t+2^t k_t^ev)/3^J_t).
  Then 1<=k_t^ev<=f_t, C_t is an integral positive pair,
  C_t(z_0)=2^t q_t and its gcd is a power of three.
  Two events t<t' in one common refinement and horizon, with D=t'-t
  and d=O(t')-O(t), satisfy
  2^D q_(t')3^J_(t')-3^(d+J_t)q_t
  =3^d(f_t-k_t^ev)-2^D(f_(t')-k_(t')^ev).
  If the left side is zero, 2^D divides q_t and the negative integer
  z=-k_t^ev follows the same next D branches to z=-k_(t')^ev.
  Otherwise its magnitude is at least 3^min(J_(t'),d+J_t).
  Cluster equality means q_t2^t/3^(O(t)-J_t) is equal.
  All boundary pairs in one cluster are powers-of-three multiples of one
  primitive positive pair C_*. For any sum-zero integer weights supported
  on that cluster at a common endpoint, the complete original quotient
  pair is zero or a scalar multiple of C_*. Its nonzero primitive direction
  and primitive precision cannot improve on C_*.
status: proved
tier: 0
depends_on: ['L4387']
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T14:34:08Z
---

# Finite event clusters have one complete primitive direction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4393_event_cluster_full_content/_proof|_proof]]: A zero-sum completion supported on one common boundary cluster has only its boundary primitive direction; the full content removes every scalar gain.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed. L528 remains open.

**Dependency roles.** [[theory/g2_divergence/L4387_finite_shadow_scope/_index|L4387]] supplies the event criterion and finite-horizon identity.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated one-cluster limitation is complete at author standing.
[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies actual pd odd-next classes through local interpolation across the available phase interval]].
The same-bank primitive-height saving remains open.
