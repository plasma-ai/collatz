---
name: theory/g1_tower/L11698_sharp_coset_cover/_refutation
desc: |
  A full lattice index and a rational dual phase give an exact all-coset counterexample.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11698_sharp_coset_cover/_refutation

***

Use the definitions of [[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|the guarded coset]]. At r=1,
(m,n,L,E,H,G)=(3,2,6,120,58,34). Its head-zero binary conditions are

    a_1+3a_2 = 0 modulo 2^39,
    4a_1+27a_2 = 0 modulo 2^18.

For example the two coefficient rows, after removal of their common
odd denominator and binary power, are (1,3) and (4,27). Eliminating a_1
gives 15a_2=0 modulo 2^18. Thus the binary index is 2^57. The ternary
functional ell has a unit non-head column; the binary lattice contains
2^120 Z^2, so imposing ell=0 modulo 3^34 multiplies the index by 3^34.

The following rows satisfy every binary and ternary condition and have
absolute determinant 2^57*3^34:

    (-1217619968393216, 405690070859776),
    (-66121429155840, 1973901598543577088).

They are consequently a basis of the full difference lattice Gamma_1.
A member of Xi_1 has coefficients

    (q_0,q_1,q_2)
       =(1,-11762120483743712/81,40736161814818380800/729).

Convert to integer coordinates by q_j=2^(3j)a_j/3^[j(5-j)]. Let

    lambda=(386896201,1161212891)
                /2292094399664563454704877568.

It is integer-valued on both basis rows. Its value on the displayed
coset representative, reduced modulo one, is

    theta=61545508426278829183936703
              /191007866638713621225406464.

Let w_j=2^(3j)z^j/3^[j(5-j)]. Every a in Xi_1 satisfies

    sum_(j=1)^2 w_j |a_j|
       >= min(theta,1-theta)/max_(j=1,2)(|lambda_j|/w_j)
       = 1082720034433269753127643168436490600448
             /4705879285174112808863457897.

This rational number is already larger than

    2(n+1)max(1,Rbin)
       = 4835703278458516698824704/4052555153018976267.

The head contributes another one to W. The strict inequality refutes
the claim for the whole coset. All displayed inputs and integer/rational
comparisons are checked by the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|exact replay]].
No large-order conclusion follows from this single obstruction.
