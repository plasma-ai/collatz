---
name: theory/g1_tower/L13121_greedy_source_image_counterexample/_proof
title: "Greedy source rounding can falsely report emptiness \u2014 proof"
desc: "Complete author argument with original source, full content and explicit scope limits."
tags: []
sources: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:01:04Z
---

# Greedy source rounding can falsely report emptiness — proof

***

Use the positive shortcut map T(x)=(3x+1)/2 for odd x and
T(x)=x/2 for even x. One ordinary positive seed x0 is fixed and C=x0+1.
At a maximal even block of length r, let L and E count all preceding
odd and even steps and put T0=L+E. Its literal deposit is
b=2^T0(2^r-1)/3^L. The prefix a is the sum of EVERY earlier deposit.
For y=x+1 the odd rule is y -> 3y/2 and an even block is
y -> (y+2^r-1)/2^r. Induction therefore gives the exact source identity
C+a=2^T0(x_before+1)/3^L. The before-block state is even, so
v2(C+a)=T0. All prefix denominators are powers of 3.

## Complete source and permitted updates

Take x0=27, C=28 and zero-based even-block index3. The entire prefix is
a=4708/6561, G=8. The next four complete blocks are

| j | L_j | T_j | r_j | m_j=L_j-G+j-v3(2^r_j-1) |
| --- | ---: | ---: | ---: | ---: |
| 0 | 10 | 13 | 1 | 2 |
| 1 | 13 | 17 | 1 | 6 |
| 2 | 17 | 22 | 1 | 11 |
| 3 | 18 | 24 | 2 | 12 |

Put Phi_j=2^(10+2j)(2^r_j-1)eta^m_j/3^L_j and
u_j=2^T_j(2^r_j-1)/3^L_j. Every correction lies in theta O,
theta=eta/3, forces two additional binary digits and one pi digit,
and must satisfy |Phi_j c_j|<=5u_j.

The greedy rule chooses a minimum-modulus correction in the entire
local coset, with ties resolved by the lexicographically least integer
shift in the basis1,eta of the coset difference lattice. Its first
three corrections in the basis1,eta are

    (0,4/3), (-1,2/3), (1,1).

Their squared sizes are16/3,3,3 and the permitted squared sizes are
1600/9,25600/729,1638400/177147. At its fourth state the ENTIRE
next local coset has minimum squared correction25/3, while the allowed
squared size is1638400/531441. The strict inequality proves failure.
The exact closest-point reduction and all ties are retained in the
shared checker; it is not a bounded ad hoc coefficient search.

## An admissible full path survives

Choose instead the four corrections

    (12,16/3), (1,7/3), (0,0), (-1,2/3).

Direct substitution checks every full binary/ternary condition and
the same four disk bounds. The final alpha is

    (154754732/129140163) - (185073664/387420489)eta.

Its least denominator is3^18. Its two ternary orders are-2 and-18,
so the complete content is3^16. Dividing that ENTIRE content from
Norm(3^18 X+3^18 alpha) gives

    J(X)=9390287888+10022418504 X+3486784401 X^2,
    J(28)=3023656976384=11*2^38>0.

The direct witness check reconstructs the ordinary orbit, full prefix,
every correction and greedy minimum; the complete image checker also
enumerates all intermediate states in the prescribed disks. Thus a
greedy failure is not an emptiness certificate for the full image.
This is one precise greedy rule and one finite ordinary source; it is
not a claim that every tie strategy fails or an H1 realization.

## Scope and controls

[[theory/g1_tower/L13120_complete_source_crt_guarantee/_index|The full coset and primitive-content formulas]]
supply the local operations. The non-greedy path stays at the same
ordinary C. The guard9(M-7)/4096 remains zero at seven. No signed-cycle,
quinary or cofinal conclusion is inferred from this finite witness.
