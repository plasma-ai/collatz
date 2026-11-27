---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/spatial_descent
title: "Spatial restriction and the price of scalar recovery"
desc: "A constant-density null column defeats free spatial descent; weighted projection and finite-cover compatibility describe the valid repairs."
tags: []
sources: []
created: 2026-10-28T22:55:58Z
updated: 2026-10-28T22:55:58Z
---

# Spatial restriction and the price of scalar recovery

***

The pointwise time Schur identity of
[[theory/g2_divergence/L10298_joint_schur_reset/_index|L10298]] survives
curve evaluation. A different operation, spatial integration followed by
inversion and then restriction, does not.

For N=1 the complete density is 3. The columns 1,sv,sw have Gram 3I on
the full lifted torus. On the old curve v=w=u^2 they have Gram

    [[3,0,0],[0,3,3],[0,3,3]],

with determinant zero; on the native curve v=u,w=u^3 the Gram is again
3I. The column s(v-w) has old energy zero and native energy 6. For any
window N its complete native energy is 2(2N+1), because time integration
leaves c_0=2N+1; including the new head gives 2(2N+3). Old null columns
cannot be discarded before native restriction. The example already applies
to source 1, so restricting to H2 does not remove it.

A valid recovery formula retains its cost. For a positive Gram field G,
let a(theta) minimize a*G(theta)a subject to a_0=1. Let a_bar minimize
that energy averaged over a chosen spatial measure among constant vectors.
Orthogonality at each theta gives

    min_a integral a*G a - integral min_a a*G a
      =integral (a_bar-a(theta))*G(theta)(a_bar-a(theta))>=0. (1)

The same formula holds on any specified finite compatibility subspace.
For source27,N6,p2 and the equal measure on {1,i,-1,-i}, the common
energy is 136/15, the mean local energy 3359593/394611 and the difference
363689/657685. This is an exact finite-measure test, not a Haar estimate.

A channelwise M=32 shift becomes 16 on even predecessors and 48 on odd
predecessors under ternary reset. These two shifts cannot silently become
one scalar multiplier. The source-27 complementary row is
s^7(u^87-u^119). L10298 repairs compatibility by retaining the entire
commutative cyclic-cover algebra. On that cover every optimizer is one
scalar function on the covering variable; the determinant identity is
lossless. It does not make (1) vanish for arbitrary averaged coefficient
spaces and does not bound the complete determinant over growing windows.

The strongest valid repair therefore leaves the exact source-dependent
cumulative bound open. This rules out free quotienting, not arbitrary
growing prediction order or a future weighted native estimate. Source4's
[[theory/g2_divergence/L10301_head_curve_cancellation/_index|linear head/curve cancellation]]
also rules out pricing these two contributions separately.
