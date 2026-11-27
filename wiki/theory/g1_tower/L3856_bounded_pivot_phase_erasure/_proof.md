---
name: theory/g1_tower/L3856_bounded_pivot_phase_erasure/_proof
desc: Proof and exact scope of L3856.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3856_bounded_pivot_phase_erasure/_proof

***

This is the author proof of [[theory/g1_tower/L3856_bounded_pivot_phase_erasure/_index|L3856]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

## Full phase erasure and exact bounded cost optimization

A further repair allows a signed endpoint correction and tests every
original pivot, including nonunit packets. For a positive strict input,
or a paid unit-letter input for which these identities hold, write

    t_i=2^b 3^p C,       P_i=sum_(j<i)t_j=2^b 3^(p+d) u,
    z=sum_j t_j=2^N v,

with C,u,v prime to six. Try the new source-containing output

    A_a=2^(b+a) 3^p u,       B_a=z-A_a,       a>=0.             (FE)

This lowers the prefix's ternary phase by d; the original source is not
replaced. The exact multiplier and column lift are

    M_a=(3^d-2^a)u/C,
    A_a=P_i-M_a t_i,
    B_a=(1+M_a)t_i+sum_(j>i)t_j.                             (FL)

All columns before i, including the source, are (1,0); the pivot column
is (-M_a,1+M_a); all columns after i are (0,1). This is an integer lift
if and only if

    2^a = 3^d modulo C/gcd(C,u).                              (FC)

The original-column mass is exactly

    V=sum_(j!=i)|t_j|+(|M_a|+|1+M_a|)|t_i|.                  (FM)

No sign, original support, full gcd or coefficient is dropped. An output
with B_a=0 is excluded from the three-coordinate consumer.

For the complete two-output norm R_a,H_a define

    D_a=log2(R_original/R_a),       S_a=log2 H_a.

The exact transport followed by the held three-coordinate premise gives

    Phi_original <= D_a+epsilon S_a+C_3(epsilon).              (FU)

Here D_a is a directly proved full norm ratio. No upper inequality is
applied to omitted splitting vertices; their residuals are already present
in B_a and the mass is (FM). This is distinct from multiplying the norms
of a circuit and then using a premise at each vertex. There is still no
claim that the signed matrix is a ranked binary assignment.

### Exact finite optimization, not a scan at selected multipliers

The declared height window is

    0<=a<=Amax,       Amax=4 bit_length(H_original).

On held H1 rows this gives S_a<=Amax+O(log H_original)=O(N). The factor
four is a test window, not an assertion that every useful linear-height
construction lies in it. The objective is R_a^64/H_a, exactly equivalent
to maximizing Phi_a-(1/64)log H_a.

For a unit pivot C=1 all exponents are admissible. Put

    G=gcd(u,v), U=u/G, V=v/G, K=N-b,
    c=3^p U, Z=2^K V.

The primitive norm is that of [2^a c,Z-2^a c], independently of the
discarded common factor 2^b G, which is retained in the certificate.
For a!=K the dyadic valuation of the difference is min(a,K). If p>0,
the difference is prime to three. Its ratio, at a fixed ternary valuation,
is a constant times

    max(2^a c,Z)/|Z-2^a c|.

It increases as a approaches the real balance point from below, and
decreases after that point. The primitive height decreases or stays fixed
on the first side, and increases or stays fixed on the second. Thus the
same monotonicity holds for every nonnegative height penalty. Retain the
nearest exponents on either side of balance, the window endpoints, and
the exceptional exponent a=K.

If p=0, at each ternary precision L solve

    2^a c = Z modulo 3^L.                                   (FR)

There is one residue class a=r_L modulo 2*3^(L-1). Start modulo three,
then test the three lifts of the exponent at each higher precision.
Keep the nearest exponents in that progression on both sides of balance,
clipped to its first and last members inside the window, and keep a=K
separately. Global window endpoints need not belong to the root class.
For example, c=1,Z=1024,Amax=3 has its optimum at a=2, with
R=256/85,H=256; the root-class minimum a=0 and global endpoint a=3
do not suffice. Once no representative is in the window, no
higher precision has one there. A zero-difference representative is
excluded, retaining its nearest nonzero neighbors. Every exponent in the
window is dominated by one of these candidates at its exact valuation
level. This proves completeness of the finite candidate set. The exact
comparisons of R^64/H certify the weighted optimum.

If a zero-difference representative persists through every precision,
stop once the period exceeds Amax and that representative is the only
one in the window: it is excluded, and no other exponent can appear at
a higher precision. Otherwise there are finitely many nonzero residuals
in the window, each with finite valuation, so a precision with no
representative is eventually reached. This proves termination as well as
completeness, including the exact-balance exception.

For C>1, (FC) is solved for every exponent in the window by a direct
baby-step/giant-step decomposition a=iB+j. No factorization or assumption
that 3 belongs to the subgroup generated by 2 is used. The solution set,
when it has two members, is one arithmetic progression. Intersect it with
the progressions (FR) by the elementary generalized CRT, then apply the
same balance argument. A singleton is checked directly. This is a full
congruence and cost optimization in the declared one-pivot family.

The exponent reduction was checked against all 20,200 exponents of 200
small signed multiplier-three/five cases. The unit-pivot optimizer was
checked against 49,898 exponents on 100 actual 20-step positive rows.
The nonunit solver was independently compared with brute force in 300
modular cases and with all 1,082 admissible exponents in the declared small
actual-row packet audit. The multiplier-five version lifts the exponent
modulo 4*5^(L-1); its uniqueness follows from v_5(2^4-1)=1 by the same
binomial calculation. These checks supplement the derivation.

### Retained-fixture outcomes

All entries below use exact optima of R^64/H in the declared window.

| Input and allowed pivots | Best pivot, exponent | Phi_new | D | S | log2(V/V_original) |
| --- | --- | ---: | ---: | ---: | ---: |
| Completed deep, all 20 unit pivots | i=1, a=815 | -26549.157636 | 26554.044879 | 25741.667064 | 0.597186 |
| Completed CRT, normalized, its unit pivot | i=2, a=1024 | -614.664637 | 459.721558 | 819.539837 | 820.539837 |
| Paid CRT, all 161 unit pivots | i=160, a=0 | -306.831804 | 310.303763 | 1153 | 0 |
| Paid CRT, unit pivots with d>0 | i=161, a=1024 | -614.664637 | 618.136596 | 819.539837 | 820.539837 |

The paid CRT optimum in the third row has d=0 and M=0: it is an old
grouping, not a phase-change success. Both nonunit normalized CRT pivots
and the nonunit paid-CRT terminal pivot have no solution of (FC) in the
window. Their failure is an exact finite congruence failure, not a reason
to assume that a different target cofactor or a two-column correction is
impossible.

On seed 135 the last-pivot optimum is a=35, with Phi=4.017922,
S=33.321928 and log2 mass ratio 34.321928. Its old Phi is 8.268681;
the entire transport loss is retained. This finite success at having a
positive new functional does not preserve a cofinal linear margin.

**Standing:** (FE)--(FU), the integer feasibility guard and the bounded
optimizer are proved at author standing. Every retained fixture fails to supply a useful
upper consumer in this class. No all-height, all-matrix or H1-only
prohibition is claimed.
