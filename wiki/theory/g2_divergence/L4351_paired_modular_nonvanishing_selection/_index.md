---
name: theory/g2_divergence/L4351_paired_modular_nonvanishing_selection
title: "Modular nonvanishing in the paired return lattice"
desc: "A normal binary Hankel order selects an integral paired-window relation whose value cannot vanish at an integer seed; coefficient height remains open."
tags: []
sources: []
id: L4351
statement: |
  Put p=243, q=128, R=115 and let epsilon be a binary word of length
  at least n+m, n>=m+1. Let Lambda_m(n) be the integral pairs
  (gamma_0,...,gamma_n,t) with sum_i gamma_i epsilon_(i+s)=t for s<m,
  and set f=t-9 sum_i gamma_i. For ell=5 or 23, if the rectangular
  matrix (epsilon_(i+s))_(0<=i<n,0<=s<=m) has column rank m+1 over
  F_ell, then Lambda_m(n) contains a vector with f nonzero modulo ell.
  On any one integral chain q v_(j+1)=p v_j-9+epsilon_j, the value
  N_0=R sum_i gamma_i v_i+f of such a vector is nonzero and divisible
  by q^m. On a positive chain |N_0|<=(v_0+1)W, where
  W=R sum_i |gamma_i|(p/q)^i+|f|. If one more actual column is supplied
  and delta_m=sum_i gamma_i epsilon_(i+m)-t is not divisible by q,
  then v_2(N_0)=7m+v_2(delta_m), independently of the modular f test.
  The rank hypothesis supplies existence only, with no bound on W.
status: proved
tier: 0
depends_on: [L4350]
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:20:17Z
---

# Modular nonvanishing in the paired return lattice

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4351_paired_modular_nonvanishing_selection/_proof|_proof]]: A normal binary Hankel order selects an integral paired-window relation whose value cannot vanish at an integer seed; coefficient height remains open.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) gives the conventions, deductions and scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch explains this result's role in the fixed-seed height problem]].

**How to verify.** Read the proof. From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared evidence specifies the finite inputs and controls]];
the infinite conclusions rest on the written arguments.

**Dependency roles.** [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the localized kernel-lifting argument used by the modular selector]].

## Roadmap

The stated proposition is proved at author standing. A uniform selected-height
bound for one hypothetical positive divergent H2 orbit remains open and is not
part of this proposition.
