---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/arithmetic_limits
title: "Finite congruence consistency and ordinary source height"
desc: "Every finite binary block code has a positive source; periodic and specified low-complexity infinite codes are excluded without deciding the full languages."
tags: []
sources: []
created: 2026-10-28T22:55:58Z
updated: 2026-10-28T22:55:58Z
---

# Finite congruence consistency and ordinary source height

***

Use one of the exact native dictionaries of
[[theory/g2_divergence/L10300_native_block_ceiling_maps/_index|L10300]]:

    qg_(j+1)=pg_j+c+e_j, e_j in {0,1},
    (p,q,c)=(9,8,0),(2187,2048,0),(243,128,-9).

For a finite word of length L, iteration gives

    q^L g_L=p^L g_0+B,
    B=sum_(i<L)(c+e_i)p^(L-1-i)q^i.

Since p and q are coprime, precisely one residue g_0 modulo q^L makes
this endpoint integral. Reducing modulo q^j and cancelling the remaining
coprime p power shows every intermediate endpoint is integral too. Its
least positive representative gives a positive strictly increasing run for
these three maps. Thus no finite binary word is universally inconsistent.
Each such test changes the source; it is not an infinite ordinary orbit.

At the middle of a length-2k word, the past fixes g_k modulo p^k and
the future fixes it modulo q^k. CRT is consistent for every choice.
Different past words give different p^k residues: peel off their last
digit modulo p, whose two choices differ by one, then divide by q.
Peeling the first future digit modulo q gives the other injectivity.
There are exactly 4^k middle classes modulo (pq)^k. The complete finite
tests use k<=7 for 9/8 and k<=4 for the other two maps. The least positive
middle states for 9/8 are 8,71,5183,101888,4136903,11241351,12646520.
Their sizes alone prove no bound for a fixed infinite source.

## Infinite periodic codes

For a repeated length-k block put d=p^k-q^k>0. The block equation gives

    q^k(d g_next+B)=p^k(d g+B).

Iteration forces q^(rk) to divide the fixed integer d g+B for all r,
so that integer is zero. For c=0, B>=0 and g>0 make this impossible.
For c=-9 the largest possible affine fixed point is 9/(243-128)=9/115,
so again d g+B>0 at every positive integer. Taking a fixed tail proves
that eventually periodic codes are also excluded. The constant-code fixed
points are 0,-1; 0,-1/139; and 9/115,8/115 for the three maps.

## Nonperiodic codes and the exact remaining input

[[theory/g2_divergence/L10302_fixed_source_code_height/_index|L10302]]
uses the same positive source to prove that equal length-k words at i<j
force q^k<=g_j-g_i<H(p/q)^j. This yields an explicit factor-complexity
lower bound and excludes eventual shifts or complements of the specified
Thue-Morse code. Its probability calculation also constructs abstract
infinite codes satisfying every simpler bound q^k<H(p/q)^j with a finite
H. That result does not assign positive integer sources to these codes.

The missing condition is positional: the residue

    r_L=-p^(-L)B modulo q^L, 0<=r_L<q^L,

must equal the SAME positive g_0 for all sufficiently large L in an
ordinary run. Neither sparse counts of r_L nor repetition restrictions
force that to fail. A conjectural connection to the full inverse-density
Schur covariance must use these actual residue locations. No such
quantitative estimate is proved, and all three full languages remain open.
