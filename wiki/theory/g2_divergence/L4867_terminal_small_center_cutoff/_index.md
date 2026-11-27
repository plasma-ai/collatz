---
name: theory/g2_divergence/L4867_terminal_small_center_cutoff
title: "Small centers cannot recur cofinally beside a bounded companion"
desc: "A divergent ordinary input and an eventually periodic positive companion force normalized carry centers toward the companion integers from below."
tags: []
sources: []
id: L4867
statement: |
  For two positive ordinary shortcut 3x+1 orbits X_t,Y_t, suppose
  X_t tends to infinity and Y_t is bounded. For any fixed integer a_0,
  put a_t=a_0+s_X(t)-s_Y(t), where s counts odd steps, and
  c_t=Y_t-X_t/3^a_t. Then X_t/3^a_t tends to zero, and c_t
  approaches the positive periodic values Y_t from below. In particular
  c_t>2/3 eventually. Thus the positive centers
  (3^a-kappa)/(2*3^a), kappa in {1,7,-1}, occur only finitely
  often on such a pair. This is conditional on the divergent input and
  bounded companion, not a claim that such a pair exists or is excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# Small centers cannot recur cofinally beside a bounded companion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4867_terminal_small_center_cutoff/_proof|_proof]]: Complete argument, hypotheses and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the stated implication at its explicit hypotheses. No independent
examination, formal verification or proof of L528 is claimed.

**Dependency roles.** No other corpus theorem is consumed. Eventual periodicity of a bounded ordinary orbit and the exact affine cycle identity are proved directly.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] retains the separate original-price,
actual-occurrence and terminal obligations. Its hardest open supplier is not
claimed to be strictly weaker than L528.

## How to verify

Read the complete statement and [proof](_proof.md), including the controls
and the limits of its application.
