---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/bounded_representatives
title: "Bounded representatives of the half-coset"
desc: "Original coefficient rows reduce the prescribed parity coset to a finite coefficient box."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Bounded representatives of the half-coset

***

There is an exact finite-box reduction. Each column of E_L contains n ones.
If delta_L<=1/2, its minimizing dual-coset vector has a representative

    a in Z^N, a=e modulo 2, H(a)<=n+1,
    ||proj_(V_L) a||=2delta_L.                             (BR)

**Proof.** Start with t=proj(e/2+z) of norm delta_L. Expand
e/2+z-t in independent ORIGINAL rows of E_L. Round those real coefficients
to integers and subtract twice that integer row combination from e+2z.
The result a preserves its parity and projection. In each coordinate the
rounding errors cost at most n, since a subset of the original rows has at
most n incident ones there. Hence H(a)<=2||t||+n<=n+1. The argument also
applies to any chosen t of norm <=1/2, not only a minimizer.

Consequently, in the nontrivial small-distance range, CP asks for a lower
bound on projections of a FINITE family of degree-L polynomials of height
<=n+1 and prescribed parity. It is not a statement about arbitrarily large
representatives. The finite family is still enormous, and the required
uniform lower bound is open.


The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence/_index|literal degree-45 Thue--Morse representative]] has height 4 and the required parity, yet its finite projection has norm about 2^(-42.517), below the infinite Mahler lower bound 2^(-9). This refutes the direct finite transfer, not L11429. The infinite projection is nonzero: its pairing with an eventual integral odd relation is odd. The terminal cofactor construction supplies such an eventual relation without a paid-degree bound.
