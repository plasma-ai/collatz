---
name: theory/models_computation/L12890_source_scale_kernel_obstruction/_proof
title: "Proof of L12890"
desc: "Power-digit progressions annihilate the two scale coefficients; native graph distances bound the remaining finite envelope."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# Proof of L12890

***

Write R_i=(g_i^(q))_q for the column of rounding digits at source phase i,
with q ordered as

    1,2,3,4,8,9,16,27,2^(8r),3^(5r).

If R_i+R_k=2R_j, any linear combination satisfies g_i+g_k=2g_j.
Three positive powers of two in an arithmetic progression are equal:
if 2^a+2^c=2^(b+1), a<c would make the left valuation a and imply
1+2^(c-a)=1. Thus a=c=b. This applies to negative power digits as well.

For each of the ten original profiles there are two such progressions
with the first eight row coordinates constant, whose last-two-coordinate
differences are independent. Hence any combination with all digits
negative powers of two has both scale coefficients zero. The coefficients
may be arbitrary integers or rationals; no cube bound is used.

For P^2 Q P^8 Q^3, zero-indexed source odd phases give

    (i,j,k)=(0,17,22),  scale difference (1,1),
    (i,j,k)=(1,72,18),  scale difference (-2,2).

The exact two-certificate table is:

| r | P^2 Q P^r Q^3: triples; differences | P^3 Q^2 P^r Q: triples; differences |
|---|---|---|
| 8 | (0,17,22);(1,1), (1,72,18);(-2,2) | (2,12,36);(-1,-1), (2,61,56);(0,-1) |
| 9 | (1,38,53);(1,0), (2,49,14);(0,-1) | (0,69,59);(-1,-1), (1,50,6);(1,0) |
| 10 | (0,32,27);(-1,-1), (0,52,42);(-1,0) | (0,10,15);(-1,-1), (0,34,49);(0,-1) |
| 11 | (0,22,27);(-1,0), (0,42,62);(0,-1) | (0,34,39);(-1,0), (3,67,57);(2,2) |
| 12 | (0,27,17);(0,-1), (4,9,56);(2,0) | (0,29,10);(1,0), (1,11,16);(-2,-1) |

The evidence driver reconstructs the source numerators, actual-would-be ordinary
residues c_i D^-1 mod q, columns and progressions with exact arithmetic.
The displayed table supplies every certificate input.
The arithmetic is conditional on ordinary source existence where used as
an ordinary residue; the finite rational profile is not called an integer
cycle.

The eight remaining rows have seven phase classes, numbered so that

    P: (0,1,2,3,4),
    Q: (0,1,5,6,2,3,4).

Their common macro kernel has U=-Kx-rho. For t_j=2^d_j put

    T_P=81t0+54t1+72t2+48t3+64t4,
    T_Q=729t0+486t1+648t5+432t6+576t2+384t3+512t4,
    K=(139T_P+13T_Q)/93312,
    rho=(3767T_P-319T_Q)/93312.

Propagate rho at each odd phase by

    2^a rho_next = 3rho+t-K.

Every native inequality is d_i-d_j<=a-1 on the corresponding directed
edge. The weighted directed diameter of this seven-state graph is four.
With min d=0, therefore max d<=4. Exhausting this *derived* finite domain
gives exactly 175 native patterns. This is an envelope of the original
row span; no lattice sufficiency is assumed. On every original profile
none is strict. On the first there are seven ties and 168 increases.
The tie K values are

    1, 9/8, 32/27, 4/3, 3/2, 27/16, 16/9.

The evidence driver reconstructs the diameter, patterns, common affine
kernel, every target phase and exact height comparisons on all ten words.
These calculations close the specified *full integer span*
calibration, not merely its {-1,0,1} cube. They do not classify all r,
all P/Q profiles, other moduli, or actual ordinary source selection.

## Binary three-letter context envelope

Let the context be t=L0 L L2. Its first digit is the digit f_(L0 L)
at its entering state; the following context starts with f_(L L2).
Every digit is in {0,1}. Filter each letter's patterns by all native
inequalities, including its exit to that shared next digit. Put
Gamma_t=sum_i w_i(2^d_i-1), using the P and Q weights above.

The affine equations have four state offsets and lambda=K-1. Their
three consistency conditions are

    Gamma_PPQ+Gamma_QPP=Gamma_PPP+Gamma_QPQ,
    Gamma_PQQ+Gamma_QQP=Gamma_QQQ+Gamma_PQP,
    17496(Gamma_PPQ-Gamma_PPP)+18432(Gamma_QPP-Gamma_PPP)
      +2048(Gamma_PQQ-Gamma_QQQ)+2187(Gamma_QQP-Gamma_QQQ)=0.

The coefficient and offsets are recovered by

    lambda=(1807/93312)*(Gamma_PPQ/256+243Gamma_PPP/3328
                         +Gamma_PQQ/2187+2048Gamma_QQQ/303993),
    rho_PP=(Gamma_PPP-319lambda)/13,
    rho_QQ=(3767lambda-Gamma_QQQ)/139,
    rho_PQ=Gamma_PPQ/256+243Gamma_PPP/3328-319lambda/13,
    rho_QP=-319lambda/13+256Gamma_PPP/3159-Gamma_QPP/243.

Substitution verifies every macro equation. For exhaustiveness, enumerate
the 16 shared-digit assignments and all binary internal patterns. Index
the admissible patterns by their load. The first two equations determine
Gamma_QPQ and Gamma_PQP; pairing Gamma_PQQ and Gamma_QQP by their
weighted sum implements the third. This gives 7182 load vectors,
including 972 letter-local vectors and 6210 contextual vectors.

For each vector, allow every realizing pattern of each context. Since
K=1+lambda>=1, its largest target value among repeated occurrences of
one context is attained at that context's largest source input. Compute
the least possible complete target maximum for each context, and then
take the largest of these minima. Shared boundary digits and offsets
have already been imposed, so this optimization loses no possible
realization. Exact evaluation on P^2QP^8Q^3 gives a maximum at least the
source maximum for all 7182 load vectors. The evidence driver performs
this complete finite enumeration from the displayed equations and does
not read cached solutions or depend on a numerical optimizer.
