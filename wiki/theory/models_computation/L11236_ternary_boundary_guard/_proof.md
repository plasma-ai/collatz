---
name: theory/models_computation/L11236_ternary_boundary_guard/_proof
title: "Proof of the ternary boundary guard"
desc: "A finite-field jump, an integral cofactor and the preceding native equation give a nonzero source value with its full price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the ternary boundary guard

***

Put p=243, q=128, R=115 and lambda=p/q. All native endpoints below
come from the one original specified in the statement.

## A finite-field boundary outside the imposed rows

Let L_3(n) be the least forward-recurrence order on the first n
letters, over F_3. A strict jump to J+1 has the same consequence as
the rational jump in L11234:

    there is no n with L_3(n)<=J and n-L_3(n)>=J+1.       (1)

The proof is valid over a field. If an order-l recurrence on n letters
fails at the next letter, interchanging its finite convolution with a
recurrence of the longer prefix shows that the new order l' satisfies
l+l'>=n+1. Applying this at the end of each earlier plateau proves
(1); after the specified jump the order already exceeds J. In
particular that jump occurs by prefix length 2J+1.

Fix 1<=c<=J and N=2J+2-c. The c+1 rows

    A_r=(h_(r+i))_(0<=i<N), 0<=r<=c,

are independent over F_3. Otherwise a nonzero polynomial of degree
D<=c annihilates N shifts of h, so a prefix of length N+D has
recurrence order at most D<=J and n-L_3(n)>=N>=J+2, contrary to
(1). A nonzero constant cannot annihilate h_0, since h_0 is a sign.
The additional last letter h_(2J+1) is included in these rows.

Choose c+1 columns on which the square matrix B formed by these rows
has determinant nonzero modulo three. The cofactors of its first row,
placed at these columns and zero elsewhere, give an integral vector W
with

    W(S)h_r=0 for 1<=r<=c,
    delta=W(S)h_0=det B != 0 modulo three.              (2)

Divide the vector by its full positive content. That content is a
3-adic unit, because it divides delta. Thus (2) survives. A c by c
sign determinant has absolute value at most c^(c/2), by the Euclidean
row bound, and is divisible by 2^(c-1), by subtracting its first row
from all the other rows. The primitive coefficients therefore satisfy

    abs(w_i)<=c^(c/2)/2^(c-1).                         (3)

This proves existence with a complete, though generally excessive,
integer price. It does not merely lift a vector in a finite-field
kernel and assume that its integer constraints vanish.

## The preceding native equation supplies nonvanishing

Because c>=1 and the imposed row consists of odd signs, sum_i w_i
is even. All native b_i are odd. Thus

    E_- = W(S)b_0/2,       E = W(S)b_1/2

are integers, and delta is even. The preceding native equation is

    q E = p E_- + R delta/2.                          (4)

Modulo three, q=-1, R=1 and 1/2=-1, so E=delta modulo three.
Consequently E is nonzero and v3(E)=0. No terminal endpoint has been
assumed to be a unit: the unit conclusion concerns this constructed
value and follows from (4).

The constraints r=1,...,c also give a homogeneous recurrence for
W(S)b_j/2 at j=1,...,c+1. Coprimality of p and q implies q^c divides
E. Equivalently, V=XW annihilates the c windows starting at the
original positions 0,...,c-1. L11231 therefore applies directly at
the original source, with

    E=V(S)b_0/2,
    abs(E)<=((b_0+1)/2)H_lambda(V)-norm_1(V)/2,
    H_lambda(V)=lambda H_lambda(W)
       <=(c+1)c^(c/2)lambda^N/2^(c-1).                (5)

This retains the endpoint at index N+c=2J+2. The integral inverse
lift of 230V has value 2qE, conductor q^(c+1), and weighted norm at
most (243/115)230H_lambda(V). If E=(g/D)(a n+b) at the unchanged
physical original n=36t_0-5, where D is the complete clearing
denominator and g the complete integer content, then the primitive
precision is 7c+v2(D)-v2(g). Both magnitude and valuation pay the
same D/g. None of these prices is removed by the boundary congruence.

## Cofinal selection and the remaining height problem

An infinite native positive ordinary binary path cannot have an
eventually periodic sign word. For a period m starting at b_j, put
D=p^m-q^m and A=sum_(r<m)p^(m-1-r)q^r h_(j+r). Then abs(RA)<=D
and F=D b_j+RA>0. Repeating the period gives

    q^(mk)(D b_(j+km)+RA)=p^(mk)F.

All endpoints are integers, so q^(mk) divides the same positive
integer F for every k, which is impossible.

If the recurrence orders over F_3 were bounded, one recurrence over
that finite field would work on every prefix. For example, among the
finitely many coefficient tuples of a fixed bounded order, the nested
sets fitting longer prefixes eventually stabilize. Its finite state
space makes the reduced word eventually periodic. The two signs are
distinct modulo three, so the original binary word would itself be
eventually periodic. Thus L_3 has unbounded strict jumps, and (2)--(5)
are available at cofinal jump indices of this same hypothetical source.

A supplier with H_lambda(V)<=C(b_0)rho^c, rho<128, at a cofinal choice
c<=J with c tending to infinity would contradict (5) and q^c|E.
The supplied bound (3) has logarithm of order c log c. It is only an
upper ceiling and does not prove that every construction must pay
that much. It does not supply the desired cofinal supplier. In
particular, low height in the homogeneous kernel alone does not
ensure a nonzero boundary residue modulo three.

## A guard for transported Pade pairs

Use L11235's notation, but allow any integer pair P_0,P_1 of degree
at most ell, with contact N, at the actual prefix v mu^i(f). Let
K=2^i, m=length(v), P=p^K, Q=q^K, and

    C_i=product_(j<i)(p^(2^j)-q^(2^j)),
    U=P^ell P_0(Q/P),   V_1=P^ell P_1(Q/P).

The fully cleared form of degree price D=m+(ell+1)K-1 satisfies at
the actual endpoint b_m

    F(b_0)=q^m (R C_i U-P b_m V_1).                  (6)

Suppose the coefficient u_ell of z^ell in P_0 is nonzero and
v3(u_ell)<5K. Since U=u_ell Q^ell modulo P, and R,C_i,q,Q are
3-adic units, equation (6) gives exactly

    v3(F(b_0))=v3(u_ell)<5K.                         (7)

Thus F(b_0) is nonzero without a real-root premise. The degree ell
must bound both polynomials; a numerator of smaller degree does not
qualify by replacing ell with its degree and forgetting the
denominator. A simple sufficient bound is 0<abs(u_ell)<p^K.

The binary conductor q^(m+NK) is unchanged. If both coefficient
norms are at most H, then at zeta=(q/p)^K
abs(P_j(zeta))<=H/(1-zeta)<=Hp/R. The complete prefix and
substitution bounds from L11235 give

    abs(F(b_0))<=757H(b_0+1)p^D,                    (8)

since p(p+R)/R<757. The physical pair is still
(115A,269A+18C) when F(b)=Ab+C, with its entire gcd divided out;
the guaranteed primitive precision is 7(m+NK)+1-v2(g). This is a
direct form at the original, with its original chart denominator paid.

## Why neither sufficient guard is automatic

For d=4 and c=2, take

    f=(-1,1,1,-1,1,1,1),
    P_0=8-15z-11z^2+15z^3+4z^4,
    P_1=8-7z-10z^2-10z^3-z^4.

Then P_0+P_1 D_f has contact at least 7. The denominator coefficients
are at most 2(d+1)=10 and both polynomial norms are at most
H_d=50. Nevertheless, with K=1 and m=0 the affine real root is
4541960489/8799273>516. It is not an integer. This refutes the
root-interval conclusion without the real guard, not the existence of
another useful row or any ordinary-source exclusion. Here u_4=4,
so (7) proves that the form cannot vanish at an integral native source.

The positive ordinary zero retained in the source-arithmetic evidence
gives the opposite necessary check. Let Gamma be its degree-12
coefficient vector and W=(X-1)Gamma. Reversing W gives P_1 of degree
13; cancelling the first fourteen coefficients gives P_0. There is
contact at least 18, and P_1(128/243)=115/243^13 is nonzero, but
F vanishes at b_0=230(389961010600340513669297705657816)-17.
Its top numerator coefficient is zero. Both sufficient guards fail;
nonzero P_1 at the real point alone would not suffice.

The complete 3x-1 cycles through 5 and 17 have respective multipliers
9/8 and 2187/2048 and zero homogeneous expanding coordinate; their
periodic words do not supply the cofinal native jumps used above. The
5x+1 cycles through 13 and 17 have multiplier 125/128<1, and are not
the stated p=243 native recurrence. The larger-alphabet floor control
loses the binary injectivity step from eventual periodicity modulo
three to periodicity of the actual signs, as well as every proposed
binary height supplier. A formal 2-adic source does not supply the
ordinary integral endpoint and magnitude hypotheses. The full
selected-tuple estimate, growing reset endpoints and universal source
coverage remain open.
