---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/inheritance
title: "Inheritance and paired source factors"
desc: "Block-floor scope, the ideal-membership nonargument, short-arc limits and exact paired-factor interpolation."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Inheritance and paired source factors

***

For an odd source cut r let B_r run through the kth odd step and omit its
final g_r zeros. If the source has native offset d, its endpoint is
2^g_r*x_r and d*S_Br=D*x_r. For concatenated B_r with total signature
(jp,jk), affine composition gives

    D_W=D*H_j, H_j=sum_(c=0)^(j-1) Q^c*A^(j-1-c),
    z_0=sum_c A^(j-1-c)*2^Lambda_c*x_(r_c)/H_j.

The source pays D, not H_j. If the numerical phase labels and
e_c=Lambda_c-pc are frozen while Q is replaced by an independent variable T,
polynomial division by H_j(T) forces every 2^e_c*x_(r_c) to agree. For odd
integer entries and e_0=0, this gives source powers. That observation does
not cover labels varying with T or other arithmetic constructions.

[[theory/models_computation/L9610_source_block_copy_floor/_index|L9610 proves the stronger integer floor obstruction]]: when
M<Q, every distinct integral block copy has all entries above their source
entries, minimum above2^k and maximum above3^k. Zero-length seams and mixed
rotations are included. It cannot descend in either extremal order.

## Ideal membership is not a word structure theorem

All source rotation numerators are D*x_r at unit offset. An accelerated odd
edge 2^a*y=3x+1 gives 2^a*(D*y)-3*(D*x)=D, even when restricting to odd
source labels. Thus their integer ideal is exactly D*Z. For a target with
D|S_W, its membership follows merely by multiplying this identity by S_W/D.
No contiguous source factor follows. Restricting coefficients to local
monomials or bounded weights would be a different, unproved statement.

The source word11100 has D5 and rational unit phases
19/5,31/5,49/5,76/5,38/5. Its three B_r are111,11001,10011. The word

    W=110110101101010

contains none of them cyclically but has S_W51695=5*10339 and
D_W13085=5*2617. At offset13085 its source minimum49723 has complete
maximum198892, while W gives a native target of maximum165610. The target
cofactor2617 is paid by the offset, not by10339. This refutes a broader
rational/native syntactic inference, not a universal unit theorem.

[[theory/models_computation/L9611_short_source_arc_exclusion/_index|L9611 excludes individual nonzero short arcs paying full D]]
when 2^|V|<x_V, under its explicit effective separation input. Weighted sums
and target proper divisors remain outside that exclusion. Exact native and
rational panels are retained as exploratory tests, not as completeness
theorems for all cycles.

## Two paired source factors

Suppose p=2h and k=2l. A half-window with exactly l ones exists: sliding
h-window counts change by at most one and opposite counts sum to2l. Write
the two halves B,C, q=2^h, a=3^l, D0=q-a and H=q+a. Then D=D0*H and
gcd(D0,H)=1. With actual source endpoints x,y,

    d*S_B=q*y-a*x, d*S_C=q*x-a*y,
    d*(S_B+S_C)=D0*(x+y), d*(S_B-S_C)=H*(y-x).

At unit offset closure pays BOTH D0|S_B+S_C and H|S_B-S_C. Conversely
these congruences give integer x,y: the quotients have the same parity,
since D0,H are odd. Positivity is a separate source condition. These are
two factors of the same full-source equation, not independent data.

If the odd positions of B,C are u_j,v_j, choose ordered integer ranks t_j
between the corresponding positions. The target half-word has
S_V=sum_j3^(l-1-j)*2^t_j and divisorD0. Test FULL D0|d*S_V and every phase
below M, then reject alternating output. Endpoint-only choices are too narrow:
the offset233 source through647 has six balanced cuts and24 distinct endpoint
words, none accepted. Allowing interior positions gives447 words and eleven
accepted necklaces, with minima

    983,1079,1111,1159,1223,1439,1535,1555,1651,1663,1907.

At cut8, B=0111011010110, C=0100011110111 and V=0110110110101 have
numerators20978,79990,26698. Here D0=1631=7*233 and H=14753. The target
maximum is6418<15490, with cofactor7 paid by its numerator.

The offset149 source through667 has eighteen balanced cuts and2880 interior
words with no accepted target. It pays D0=502829 in S_B+S_C but not
H=3691475 in S_B-S_C. At cut6 their numerators are8049805 and12063355.
The offset233 example pays H but not D0 in those unit numerators. Neither
one-factor premise supplies the missing unit forcing theorem.

Repeating an arbitrary word twice gives identical halves and no new rank
choices. The construction therefore does not cover coprime signatures. This
is why cumulative rounding uses whole source rotations of unchanged type.
All these statements are conditional identities or exact native tests;
ordinary unit existence remains open.
