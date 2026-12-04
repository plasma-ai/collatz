---
name: theory/g0_cycles/L8604_all_lower_transport_gaps_zero/_refutation
desc: "Exact nonzero close witness and a full cyclic family refuting eventual zero gaps."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8604_all_lower_transport_gaps_zero/_refutation

***

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the literal source and canonical conventions]].

**Exact finite counterexample.** Take K=41,E=65, ten type-zero blocks,
permutation indices (0,0,0,0,1,2,0,0,0,0), using the order
(3111,1311,1131,1113), and closing exponent k=5. This is a positive literal
BOD source at an upper convergent. Its denominator is
D=420491770248316829; all states exceed one. The two triangles are

    (2,6,33),   coefficients (-1,3,-2),   unit -1/48,
    (4,8,35),   coefficients (-3,7,-4),   unit -1/216.

Both actual primitive divisors are one. Their complete barycenter identities
and actual amplitudes match, with common upper word 11 and epsilon=1, but

    Z = 515547687689892864/420491770248316829
      = (x_6-x_2)/96,
    0 < Z < 2.

The original pair is strict. `wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/nonzero_ll_probe.py` reconstructs the exact
word and all states. This is a rational counterexample to a zero-gap
assertion, not an integer cycle or an asymptotic avoiding source.

**Arbitrarily large-period nonzero family, author argument.** Let all M
climb blocks be 3111, with K=4M+ell, ell in {1,2,3,4}, the BOD upper
convergent total E, and k=E-6M-(ell-1). Set beta=81/64 and

    phi_0=-179/17, phi_1=-65/17, phi_2=-89/17, phi_3=-125/17,
    Y=x0-phi_0,
    Y = 2^(6M) B_ell/(17D),
    B_ell=179*2^(ell-1+k)-162*3^ell-17*2^ell.

At a climb index i=4j+p,

    x_i=phi_p+mu_i Y,
    mu_i=3^i/2^(6j+(0 if p=0 else p+2)).

These formulas satisfy the whole closing identity, not just a free prefix.
For k sufficiently large, v2(Y)=6M+3 at ell=1 and 6M+1 otherwise;
v3(Y)>=0. The source minimum tends to infinity.

Choose a=4j+2 near the beginning, b=a+4, and c=4j'+1 near the end,
with the actual mantissas

    8/5 < x_a/2^h_a < 7/4,
    9/5 < x_c/2^h_c < 19/10.

Such positions exist within a fixed number of rows of the endpoints for
every sufficiently large source in this family. An exact certificate checks
that the 121 dyadically reduced values beta^j, 0<=j<=120, have maximum
cyclic multiplicative gap below 101/100. Multiplication by any positive
mantissa rotates this same finite point set. Its inverse point set has
the same maximum gap, which covers the backward terminal selection.
The inner intervals
(13/8,55/32) and (29/16,15/8) have ratios 55/52 and 30/29, both larger
than 101/100, and lie strictly inside the displayed windows. The fixed
bounded phi_p errors tend uniformly to zero, so this covering persists
for the actual states. One can take a,b,a+2,b+2 in the first 489 rows
and c,c+2 in the last 489; hence every fixed C log K endpoint domain
eventually contains them.

The lower height gaps before and after shifting by 11 are both 1. Both
lower heights increase by 1, the terminal height increases by 2, so
epsilon=1. Put X=h_c-h_b. The raw forms, in temporal orientation, have
g=g'=1 and positive sign. Their exact contents are

    (s,t)=(X+3,1),    (s',t')=(X+2,3).

Indeed the constant part of the first raw form is
2^X(phi_1-phi_2)=2^X*24/17. Every Y term has larger binary valuation:
at the latest eligible c, 6M-S_c>=3, and the fixed initial terms have
valuation 6M-O(1)>X+3. Its ternary content is 1, since every Y term
has ternary valuation at least a>=2. After shifting by 11 the constant
is 2^(X+1)*54/17; the same inequalities give binary content X+2 and
ternary content 3. Actual amplitudes therefore agree exactly, and

    Z=(x_b-x_a)/(3*2^(X+4)) > 0.                (NONZERO)

This refutes an eventual universal *zero-gap* assertion on BOD. It does
not assert an eventual ordinary-size close-gap bound or uniform properness
for this entire special family; neither is needed to refute zero gaps.
`wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/periodic_nonzero_ll.py` checks the formulas and exact actual amplitudes
at K=306,E=485 and K=15601,E=24727. The first gap is nonzero but not close;
the second is close. Both checked sources have an original strict pair.
At the larger source the labels are (30,34,15457)/(32,36,15459), X=1309,
and the actual contents are (1312,1)/(1311,3). These witnesses support,
and do not refute, [[theory/g0_cycles/L8603_actual_lower_barycenter_projection/_index|the zero-or-original-pair theorem]].
