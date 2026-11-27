---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/coupled_cores
title: Coupled source cancellation and the final image
desc: "Exact coupled-cycle precision, bounded cofactor content, separate final-image price and an actual-root signed-recombination control."
tags: []
sources: []
created: 2026-10-29T07:08:33Z
updated: 2026-10-29T07:08:33Z
---

# Coupled source cancellation and the final image

A fully paid nonzero original value would feed the integer contradiction
for [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_cores|complete interval reduction]] exposes a genuinely coupled
three-row source matrix. Here its entire signed source cancellation,
cofactor content and final affine content are distinguished. The missing
estimate remains a quantitative bound on a selected class outside the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/transport|exact actual-root kernel]].

## Original-source conditioning preserves one affine functional

For the complete even-letter source F(z)=sum c_k z^k, put q=2/3 and
S_k=sum_(l<=k)c_l q^l. Fix the same original C=x0+1 at all orders.
For arbitrary increasing row and column tuples, let

    V_ij=S_(I_i+J_j)-S_(I_i+J_(j-1)),
    u_i=(-1)^i det(V with row i deleted),
    A=sum u_i, B=sum u_i S_(I_i+J_0).

Because u annihilates every complete interval column, for every selected
column J_j and every scalar X,

    A X+B=sum_i u_i (X+S_(I_i+J_j)).                 (P1)

On an actual original positive orbit, each term at X=C is exactly its
complete prefix value

    C+S_k=2^(k+E_k)(x_k+1)/3^k,

where x_k is the state after all even letters at odd ordinal k. Thus
conditioning the cofactor formula on current states does not introduce
an additional linear constraint: it gives different exact expressions
for the same original affine functional. Integrality and any additional
size or H1 information may still matter, but the identity alone supplies
neither a new polynomial direction nor a smaller norm. The following
calculation retains the signed cancellation which that identity permits.

## An all-order genuinely coupled three-row family

Use the unit-ramp calibration

    q=2/3, R_k=k(k+3)/2, z_k=2^k q^R_k,
    S_m=sum_(R_k<=m) z_k, xi=-sum_(k>=0)z_k in Q_2.

For b>=2, put h=b+3, L=b+7 and choose

    I=(0,R_(b+2),R_(b+4)), J=(0,L,2L).

Write a=z_h, b1=z_(h+1), c=z_(h+2), d=z_(h+3), and

    P=S_L-1, Q=S_(2L)-S_L.

The complete interval matrix is

    [P, Q], [a, b1], [c, d].

Indeed the first later interval in either lower row contains exactly one
reset, and the second contains exactly the next one. For the second lower
row the second reset is at displacement 2b+13, while the right endpoint
is 2b+14. The next reset lies beyond the endpoint. The complete cofactor
vector and original affine coefficients are therefore

    u0=ad-b1*c=-(5/9)b1*c,
    u1=Qc-Pd, u2=Pb1-Qa,
    A=u0+u1+u2,
    B=u0+u1 S_(R_(h-1))+u2 S_(R_(h+1)).             (P2)

All prefixes in B are present. No row is forced out. At b=8 this is exactly
the fixture I=(0,65,90), J=(0,15,30).

Let Rtail=sum_(R_k>2L)z_k and Etail=sum_(k>=h+4)z_k. Substituting the
THREE complete tails for xi+S in (P2), and collecting P and Q only after
that substitution, gives

    A xi+B=(dP-cQ)(c+d)
      +((d-b1)P+(a-c)Q) Etail
      +(b1*c-ad) Rtail.                            (P3)

For example, xi+1=-(P+Q+Rtail),
xi+S_(R_(h-1))=-(a+b1+c+d+Etail), and
xi+S_(R_(h+1))=-(c+d+Etail). Expanding these three terms proves (P3).
The much earlier candidate leading terms cancel. Bounding the original
three summands separately would miss this genuine improvement.

Put r_k=R_k+k=v2(z_k). If k is the last reset index with R_k<=L, then
k>=3 and the first deposit in Q has order at least b+12. The first
deposit of P has order3. Consequently

    v2(dP-cQ)=r_(h+2)+b+11,
    v2(c+d)=r_(h+2).

The first term in (P3) has order 2r_(h+2)+b+11. The coefficient of Etail
has exact order r_(h+1)+3, and Etail starts at order
r_(h+2)+2b+17. Their product is exactly two bits above the first term.
The first reset after 2L has index at least5 and order at least2b+20;
the Rtail term is also at least two bits above the first. Hence

    v2(A xi+B)=2r_(h+2)+b+11.                      (P4)

In both A and B, u2 is the unique summand of least binary order:

    v2(A)=v2(B)=r_(h+1)+3.                         (P5)

The prefixes multiplying u1 and u2 are binary units. Thus after the
ENTIRE affine coefficient content is divided, the primitive pencil
p_b(X) has exact valuation

    e_b=v2(p_b(xi))=R_(b+5)+3b+20.                 (P6)

This is an exact valuation, not just a matching lower bound. In particular
it proves nonvanishing at the formal source xi. It does not prove that xi
is an ordinary integer or substitute xi for the original C.

## Cofactor content and final-image content are different

Let H0=R_h+R_(h+3). The common rational denominator of u0,u1,u2 divides
3^H0, and the numerator of 3^H0 u0 is a power of two times -5. It follows
that the ENTIRE common cofactor content away from2 and3 is either1 or5;
there is never a higher power of5 or another prime at this stage.

There is also an exact criterion for the factor5. Modulo5, z_j is1 for
even j and2 for odd j. Put

    Z_m=3 floor(m/2)+2(m mod2) modulo5,
    k=max{j:R_j<=L}, ell=max{j:R_j<=2L},
    tau=2 if h is even, tau=3 if h is odd.

Then the cofactor content is5 precisely when

    Z_ell=(1+tau)Z_k modulo5.                      (P7)

This is just u2=0 modulo5, which also makes u1 zero since the lower
two rows are proportional modulo5. The coefficient u0 contains only
one factor5, making the criterion exact.

The final ORIGINAL AFFINE coefficients can acquire extra content after
the prefix values are combined. To pay it, set

    H=H0+3, m=r_(h+1)+3,
    Astar=3^H A/2^m, Bstar=3^H B/2^m,
    g_b=gcd(Astar,Bstar)>0.                        (P8)

Both starred quantities are odd integers. For denominator clearing,
the largest possible denominator exponents of the terms in B exceed
H0 by at most3: use R_k<=L and R_ell<=2L in the four products
Qc S_(R_(h-1)), Pd S_(R_(h-1)), Pb1 S_(R_(h+1)), and
Qa S_(R_(h+1)). The term u0 has denominator exponent exactly H0,
strictly larger than those of the other terms in A. Therefore
v3(Astar)=3, and the ternary part of g_b is at most27. Every other
factor of g_b is retained in the complete primitive pencil.

It would be FALSE to bound g_b by the common cofactor factor times27.
At b=17, the cofactor content is1 but g_b=513=27*19. At b=19 the same
cofactor content1 gives g_b=189=27*7. The image after the original prefixes
are combined has its own arithmetic content. This is an explicit reason
the fixed curvature factor5 does not settle the full primitive price.

## The real norm after all signed cancellation

For b>=70, the two affine coefficients in (P2) are both negative. Thus
the primitive orientation has two positive coefficients. Here is a
uniform proof, rather than an extrapolation of the finite examples.

Put t=b1/a=2q^(b+5). Then

    c/a=q t^2, d/c=q^2 t, t<1/3.

The positive real series satisfies sum_(j>=1)z_j<2: its first term is
8/9, and the sum beginning at z2 is at most128/147. Thus P<2 and
S_m<3. Since L>=R_11, k>=11, and

    Q/t >= z_(k+1)/t >= q^4(4/3)^k >4,

we have Q>2tP. Also a<=Q, since the sequence z_j decreases and the first
reset contributing to Q occurs before index h. These inequalities give

    u0<0, 0<u1<cQ, -aQ<u2<-aQ/2,
    u1+u2<-(1/3)aQ.

Hence A<0. Since S_(R_(h+1))>S_(R_(h-1))>1, they also give B<A<0.
Bounding each cofactor with these same inequalities proves the uniform
two-sided scale

    aQ/3 <= |A|+|B| <= 11 aQ.                     (P9)

Let kappa be the first reset index after L. Its deposit is the first term
of Q; successive deposits decrease by a ratio below1/2 at these indices.
Thus log2 Q=kappa-(log2(3)-1)R_kappa+O(1), with a uniform constant.
Writing alpha=log2(3), beta=alpha-1, equations (P8)-(P9) give

    log2(|Astar|+|Bstar|)
      =alpha R_(h+3)-h+kappa+3alpha-6-beta R_kappa+O(1).

Since kappa=O(sqrt b) and R_kappa=b+O(sqrt b), the COMPLETE primitive gain
obeys

    e_b-log2 ||p_b||_1
      =-(beta/2)b^2+log2 g_b+O(b).                 (P10)

The bounded cofactor content cannot pay that quadratic deficit. A useful
cofinal gain in this family would require quadratic growth of the final
image content g_b, of the displayed size. No upper bound or lower bound
of that strength on g_b is proved. In particular (P10) is not an
all-order impossibility theorem for this family or for arbitrary minors.

For a positive ordinary C and a primitive p_b=A_b X+B_b in the positive
orientation, the exact consequence of (P9) is

    ||p_b||_1 <= p_b(C) <= C ||p_b||_1, C>=1.      (P11)

Thus the proposed further saving by conditioning this already-cancelled
value on the original positive source is unavailable: its value has the
same scale as its complete coefficient norm. This is an all-order
failure, for b>=70, of that SPECIFIC repair. It does not discard the
additional image content g_b or a different signed construction.

## Repair by signed recombination: the actual-root kernel reappears

Subtracting two positive pencils can change their sign pattern, so (P11)
does not rule out that repair. Its exact first test, however, must retain
the actual-root kernel. Let p=aX+b and q=cX+d be independent integer
affine pencils, and let C be the original integer. Put

    v=p(C), w=q(C), g=gcd(v,w), Delta=ad-bc.

When v,w are nonzero,

    (w/g)p-(v/g)q=(Delta/g)(X-C).                  (P12)

The multiplier is an integer, since the left side has integer
coefficients. Dividing its full coefficient content therefore produces
exactly X-C, up to sign. Independence of the input pencils and their
individual nonzero values give no nonroot guard on the signed primitive
output.

This happens on ONE actual original exit, not a formal source or a moving
realizer. For x0=62, C=63, the complete source minors at

    I=(0,2), J=(0,3), and I=(0,3,7), J=(0,4,9)

give primitive pencils

    p=X+1, q=1006681 X+3687961,
    p(63)=64, q(63)=67108864,
    1048576 p-q=41895(X-63).                       (P13)

Both inputs have positive coefficients and are nonzero at C. The short
primitive root is nevertheless present in their signed image. This
does not refute a paid nonroot recombination theorem; it refutes using
input positivity, rank two, or final primitive reduction as that theorem.

**Post-mortem and remaining link.** The complete prefix cancellation was
real and is now paid exactly by (P6). It does not supply the missing
original-value price: sign coherence closes the proposed source-size
repair, and (P13) closes the proposed automatic nonroot guard after
signed recombination. The remaining quantitative options are (i) a
bound on final-image content g_b with the quadratic scale in (P10),
or (ii) a selected class outside the actual-root kernel in a growing
cofactor or contact image, with its integral lift and full coefficient
height. No credible all-H1 estimate for either is produced here. The
first is only a calibrated ramp question and still has arbitrary-H1
acquisition missing. The second is the existing the selected-value gap, with an explicit
arithmetic quotient rather than a new claim of strict weakening.

The full supplier on actual H1 integer sources remains equivalent to
L527 by the integer consumer and converse vacuity. A proposed tool on
that equivalent form must bound the norm of a nonzero evaluation class;
ordinary cofactor content or an arbitrary short primitive representative
is insufficient. No K standing or independent verification is asserted.

## Exact evidence and scope

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|complete evidence entry point]] checks45 coupled fixtures:
b=2 through40 and b=50,60,69,70,80,100. It compares complete raw
determinants to (P2), verifies (P3) using enough literal bits to certify
the undivided value, checks every content factor and the exact primitive
valuation, and keeps the original-source variables in the actual controls.
All45 complete gains are negative by integer comparison. At b=8 the
exact primitive order is148 and coefficient-norm bit length168; at b=100
they are5990 and8994. This is not an all-order bound on g_b.

Complete actual-source column shifts are checked for ordinary seeds
7,62,2942, signed-three seed10 and quinary seed8. Three nonroot input
pairs yield their original-root syzygies; (P13) is a retained exact
witness. The positive signed-three and quinary roots X-9 and X-25
survive. The original seed-seven coordinate is C=8, not the bank M
in Delta(M)=9(M-7)/4096.

**Current verification record.** The displayed all-order deductions are
author-recorded, without independent review. The finite tests are
recomputed from complete source definitions and retained exact witness
coordinates, not cached success. Neither the formal ramp source nor
its finitely realized prefixes are asserted to be one positive integer
infinite orbit. L527 and the fully priced nonzero-value selection
requirement remain open.
