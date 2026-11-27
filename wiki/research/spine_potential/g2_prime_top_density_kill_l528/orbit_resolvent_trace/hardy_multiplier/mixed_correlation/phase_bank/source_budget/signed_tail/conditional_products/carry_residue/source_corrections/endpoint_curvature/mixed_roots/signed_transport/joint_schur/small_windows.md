---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/small_windows
title: "Native block languages and small real windows"
desc: "Exact nearest-integer prices for the three-step language and invariant GE class, with the positive one-sided eleven-step window and the remaining exclusions open."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Native block languages and small real windows

***

Use [[theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_index|L10303]] for the general window equivalence and [[theory/g2_divergence/L10300_native_block_ceiling_maps/_index|L10300]] for the native dictionaries:

## The three-step language

An infinite positive ordinary {110,101} orbit exists iff some eta>0 has
||eta(9/8)^j||<=1/9 for every j. The guarded source is h=g, x=2g-5,
after one fixed finite shift if needed for positivity of x.

## The GE language

An infinite positive ordinary GE_bin orbit exists iff the corresponding
window at 243/128 and radius 1/243 exists with

    128 round(eta)-1_(eta<round(eta)) = 106 mod115.

The sign test is valid because r_0 cannot be zero. This is EXACTLY the
invariant class h=115g-9 required by the native dictionary. No other class
is silently included or excluded.

## The eleven-step language

The eleven-step pair remains the guarded map
2048g'=2187g+e, e in {0,1}, on residues {0,221}. Its real asymptotic
parameter satisfies

    xi(2187/2048)^j = g_j+rho_j,
    0<=rho_j<=1/139.                                (W2)

Thus the necessary window is Z+[0,1/139], with a positive residual. The positive error follows
directly by summing the positive future digits. No converse from this
one-sided window is proved. Locally it allows digits beyond {0,1}: take
g_0=442, xi=442+2/2187, g_1=472. Then xi(2187/2048)=472 and both
residuals lie in the proposed window, but 2048g_1-2187g_0=2. This finite
example refutes the local digit-inference step, not an infinite converse.

## Published formulation and exact implication directions

The published approximate-multiplication definition is map (1.1), Section 1, p.1838 of [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas and Mossinghoff, Lower bounds for Z-numbers, Math. Comp. 78 (2009), 1837–1851]]. Section 2, pp.1839–1840, defines the one-sided generalized Z problem. Only definitions are used; no source nonexistence theorem is consumed. At author scope the exact directions are

    L528 => termination of the three guarded maps in their stated domains,
    nontermination of any stated domain => not L528,
    L528 => no Z_(9/8) and no Z_(2187/2048),
    L528 => for every eta!=0, ||eta(9/8)^j||>1/9 infinitely often
         => inf_(eta!=0) limsup_j ||eta(9/8)^j|| >= 1/9.

The last spectral inequality alone is weaker than termination: it does not
exclude equality at limsup=1/9 with all values in the closed window. No
classical 3/2 reduction is known here. No generalized Z_(243/128) arrow
is asserted from the invariant-class GE condition.

## Scope and complete source prices

All three infinite ordinary languages remain open and lie in H2(3),
H2(3) and H2(4), respectively. None covers arbitrary H2. The complete
original fixtures 61570880603/42, 106603/24 and 924287004271/44 have
preperiods 200,111,291 and period 2. Their cycle-filter comparison energies
are 410,232,592, including the original head, final native block and
eventual tail. Their finite convergence is not an infinite language exclusion.

The infinite window proof uses one ordinary source. Finite realizations
of different words use different sources and are countertests only.
The signed 3x-1 control retains its positive cycles; the constant codes
corresponding to negative ternary points -5,-7 have eta=0 and fall outside
the positive growing-source hypothesis. No native-five prefix is a
divergence theorem. No best-published-bound claim for 9/8 is made here.

The [symbolic and source-height tests](symbolic_residue_limits.md) retain
the additional integrality condition not captured by the real window.
