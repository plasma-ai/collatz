---
name: theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control/_proof
title: "Proof of L11603"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11603

***

The control is defined and integral at every step, since its digits exhaust the two residues modulo 2. It has y_j>=2*(3/2)^j and y_j<=3*(3/2)^j. For a source-nonzero kernel row, the full conductor gives

    H_(2/3)(a) >= 2^L/[3*(3/2)^(N+1)].

Suppose the asserted limsup lower bound for the last minimum were false. For every sufficiently large N there would then be a rational-spanning family of integer rows strictly below this conductor threshold. L11600 on any sufficiently long consecutive chain contradicts the displayed positive growth. Hence

    limsup log2(lambda_N)/N >= 3/4-log2(3/2).

The finite packet bound in L11601 gives the comparison sequence B_N. Fibonacci growth implies

    log2(B_N)/N -> log2(phi)-log2(3/2).

Subtracting this limit gives the second inequality. Its right side is positive because phi^4<8. Thus the ratio to the local packet estimate has a positive exponential limsup. This does not identify the primes or individual transitions responsible for the charge.

For the finite assertions, the retained inputs give an integer D>0 and integer vector V. The evidence regenerates the word from the unchanged source 2 and computes a saturated integer kernel basis by a unimodular HNF transformation. It verifies

    D divides V.a for every basis row a,
    V.a is nonzero for at least one basis row,
    max_i |V_i|/(D*(128/243)^i) < 1/R,

where R=300 at N120 and R=6 at N60. Linearity extends integrality of V.a/D to the whole kernel. Every row with weighted norm at most R has |V.a/D|<1 and therefore V.a=0. Such rows lie in a proper rational hyperplane and cannot span K_N. This proves the strict last-minimum bounds. The integer functional, not a particular large reduced row, is the certificate.

The final input contains the whole word,D,V. Verification recomputes all pairings and the exact rational norm. It does not use the much larger weighted-Gram discovery calculation or any cached success flag. The word is a positive 3/2 ceiling word, measured at GE's weight for these finite tests. The asymptotic result uses the control's own weight 2/3 and actual conductor 2^L. No transfer to a positive GE path or to an unbounded GE-weight lower bound is asserted.
