---
name: theory/models_computation/growing_burst_arithmetic/L8212_binary_block_z_dictionary/_proof
title: "Two expanding block classes and their Z-number implications"
desc: "The proof at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-12-09T08:21:53Z
---

# Two expanding block classes and their Z-number implications

***

For each ordered pair, let epsilon select its first or second word. Direct affine composition gives

    8x'=9x+5+2epsilon,
    2048x'=2187x+2363+128epsilon, 2363=139*17.

For the first pair every block start is odd; put g=(x+5)/2. Then 8g'=9g+epsilon. Conversely, integrality gives g=-epsilon mod8, so x=2g-5 is respectively 11 or 9 mod16. These have the required length-three words, and the computed endpoint is 2g'-5. The positive integers g=1,2 admit no first legal transition; every infinite positive path therefore begins at g>=3 and gives x>0.

For the second pair, both offsets are 59 modulo128 and 2187=11 modulo128. The actual block guard implies x=-17 mod128, so g=(x+17)/128 is an integer and

    2048g'=2187g+epsilon.

All guarded block starts, including the first, have this form. Conversely this integer recurrence gives g=13epsilon mod16, hence x=128g-17 is 2031 or 1647 modulo2048, the exact length-eleven residues of the words. Its affine endpoint is 128g'-17, so it also has the next guard. A positive ordinary x gives g>=1, and positive g gives positive x. A finite block without the next block's guard need not end in the chart.

For completeness, endpoint integrality for a prescribed shortcut word determines its full parity residue. Inductively the two lifts of a length-j parity residue modulo2^(j+1) give opposite next parities, because the odd multiplier accumulated in j steps is odd. Thus every length-ell word has exactly one residue modulo2^ell; its affine numerator has odd x coefficient and hence the same unique residue. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This justifies all intermediate parity conditions used in the converse.

Both affine block maps have multiplier greater than one and strictly positive offsets on positive x, so an infinite block path tends to infinity. In the normalized convention qy'=py+(p-q)epsilon, the first class has y=g, while the second has y=139g in the coset 0 modulo139. No coset is discarded.

To prove the Z-number implication, write g_j=floor(xi(p/q)^j), f_j={xi(p/q)^j}. Then

    qg_(j+1)-pg_j=pf_j-qf_(j+1) in (-1,p/q).

The expression is an integer, and both ratios lie strictly between one and two. It is therefore 0 or1. At a sufficiently late index the g_j are positive, and in the first case at least3. The preceding charts give the claimed ordinary positive path. No converse Z-number implication, and no implication involving the classical ratio3/2, is asserted.

If the block start is reached from an earlier original by 2^t x=3^s n_0+B_t, the unreduced identity is respectively 2^(t+1)g=3^s n_0+B_t+5*2^t or 128*2^t g=3^s n_0+B_t+17*2^t. These preserve the full original bank.
