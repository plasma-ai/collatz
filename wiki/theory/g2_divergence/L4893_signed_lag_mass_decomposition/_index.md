---
name: theory/g2_divergence/L4893_signed_lag_mass_decomposition
title: "Signed lag mass with complete prefix boundaries"
desc: "An exact signed lag sum retains the completion defect; finite burst and preparation controls isolate the missing ordinary-source estimate."
tags: []
sources: []
id: L4893
statement: |
  For the shortcut 3x+1 map and an odd ordinary n>=3 put h=(n-1)/2,
  X_t=T^(t+1)n, Y_t=T^t h, a_t=s_n(t+1)-s_h(t),
  q_t=3^max(-a_t,0), c_t=q_t(X_t+1)-3^max(a_t,0)(Y_t+1),
  E_t=c_t/q_t and G_t=3^(s_n(t+1)-1)/2^t. Set
  D_t=4E_t+2(3^a_t-1). For every finite H>=t,
  sum_(u=t+1)^H (G_t/G_u)(3^a_u-1)=D_t-(G_t/G_H)D_H.
  If both ordinary tracks diverge, the infinite sum L(t) converges
  absolutely and equals D_t-4G_t Delta, where
  Delta=(3/2)(Lambda(n)-2Lambda(h))=lim E_t/G_t. Thus L(0)=4-4Delta.
  With Delta=0 and eventually bounded lag, cofinally bounded |L(t)|
  is equivalent to cofinally bounded |c_t|.
  During d consecutive Y-odd steps starting at lag A, with X-even
  offsets 0<=i_1<...<i_m<d and z=2/3, the finite lag mass is
  B_d=2(3^A-1)-4 sum_(k=1)^m 3^(k-1)z^i_k
       +2(3^m-3^A)z^d.
  If |a|<=K throughout this block, |B_d|<=2(3^K+3^(2K)).
  The finite identities also hold for integer-carry formal words.
  No signed-mass bound on an infinite ordinary H1/H2 pair, defect
  selection, source-preserving operation, or exclusion of L528 is asserted.
status: proved
tier: 0
depends_on: [L4880, L4887, L4890]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T13:04:14Z
---

# Signed lag mass with complete prefix boundaries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/_proof|_proof]]: The half-unit coordinate telescopes exactly, and its terminal boundary is the completed original defect.

[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/controls|controls]]: Exact controls refute local sign and terminal-carry shortcuts while leaving an ordinary-source signed-mass supplier open.

[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/evidence/_index|evidence/]]: Recompute finite identities, complete ordinary controls, preparation minima and every retained original lift.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md) gives the
finite and completed identities. The [controls](controls.md) give exact
counterexamples to two local sign inferences and finite preparation
choices with their original-source prices. They do not settle L528.

**Dependency roles.**
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|Ordinary completion]]
supplies the finite positive limits and reciprocal summability used in
the infinite identity.
[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|The formal feedback path]]
tests the inference from eventual negative lag and the original total
mass to bounded carry; it is not an ordinary infinite source.
[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_index|The coupled block construction]]
supplies the fixed ordinary burst controls, initial block and local
quietness conditions used by the finite preparation searches.

## Roadmap

The stated identities are proved at author standing. Their signed
preparation-plus-burst mass still needs a source-conditioned bound on
one ordinary H1/H2 pair. A tested finite repair minimizes carry divided
by its whole prefix multiplier, but changes the original cylinder.
An infinite extension, cumulative defect control and ordinary source
stabilization are separate open obligations in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|complete argument]].

## How to verify

Read the proof and controls, then run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4893_signed_lag_mass_decomposition/evidence/main.py

The [evidence description](evidence/_index.md) specifies the finite
scope, exact witnesses and dependencies. The computation proves no
infinite ordinary occurrence or stabilization statement.
