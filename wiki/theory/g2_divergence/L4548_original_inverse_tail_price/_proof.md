---
name: theory/g2_divergence/L4548_original_inverse_tail_price/_proof
title: "Original-source inverse tails — argument"
desc: "Derivation of the full original divisibility, attachment bound, price threshold and two literal noncycle guards."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-12-09T08:21:53Z
---

# Original-source inverse tails — argument

***

Use the definitions of T,u,d,Psi in
[[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_index|L4547’s ordinary normalization]]. For a binary word V of length l and weight v,
write F_V(x)=(3^v x+c)/2^l. Starting with c=0, appending bit epsilon
updates c to 3c+2^l if epsilon=1 and leaves c unchanged if epsilon=0.
The length and weight are updated after this operation.

A word prescribes one residue class modulo 2^l. Its affine endpoint is
integral exactly on that class: induction on length proves this by checking
the first branch and then dividing its parity congruence by two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus an
ordinary source with an integral formal endpoint follows the entire word
literally. If it is positive, all its intermediate T states are positive.

## Full original normal form

The negative cycle -5,-7,-10 has parity word 110. For
n=8^N-5, 0<=t<=3N, write t=3j+p, p in {0,1,2}. Then

    O=2j+p, b_p=(5,7,10)_p,
    x_t=3^O(n+5)/2^t-b_p.                            (1)

This follows by induction on the literal prefix (110)^N. The same formula
holds through any t when d(n)=2 and n=-5 modulo 2^t.

For a nonempty V starting in zero set

    H_p=3^v-c-2^l b_p.                               (2)

H_p is negative: inverse even and odd branches send every negative real
number below -1 to a number below -1, and the final inverse branch, for
the first symbol of V, is doubling. Hence F_V^(-1)(-b_p)<-2 and
H_p=3^v(F_V^(-1)(-b_p)+1)<0. The carry c is even, since V starts in
zero, so H_p is odd. In particular H_p is nonzero and v3(H_p) is finite.

Write a candidate source z=2^d W-1, W odd, whose word is 1^d V. After
its first d odd steps the value is 3^d W-1. Matching its V endpoint to
(1) gives the exact equation

    3^(d+v) W = 2^l 3^O (n+5)/2^t + H_p.            (3)

Set r=d+v-O. Every paid predecessor in the stated shadow window has
r>0 by [[theory/g2_divergence/L4546_shadow_predecessor_odd_surplus/_index|L4546’s all-length odd-surplus obstruction]]. Since (n+5)/2^t is an integer,
(3) forces 3^O | H_p. With J=H_p/3^O it becomes

    d=r+O-v>=0,
    W=(2^l(n+5)/2^t+J)/3^r,
    z=2^d W-1>0,
    W positive odd, (W,d)<((n+1)/4,2).               (4)

Conversely these conditions give an ordinary positive z and the prescribed
integral affine endpoint. The parity-residue observation makes the word
literal, so T^(d+l)z=T^t n. Payment is at the original n. There is no
change of endpoint or infinite formal source in this construction.

For fixed V and p, equation 3^O | H_p is exactly

    0<=2j+p<=v3(H_p), t=3j+p.                       (5)

Intersect with t<=3N for the finite shadow window. Thus every tail has
finitely many candidate attachments, even if its length is shorter than t.
The number of tails remains unbounded; (5) supplies no successful tail.

To justify completeness of the form 1^d V for paid words, exclude pure
odd words. On each interior shadow triple the initial value is
9^j 8^(N-j)-5, with depth two and odd part
9^j 2^(3(N-j)-2)-1. This odd part is at least u(n) and is not divisible
by three: for j=0 use N odd, and for j>=1 reduce modulo three. The
next two states have the same smooth core and total smooth depth two.
At t=3N the smooth core is 9^N-4>u(n). Therefore the whole window
satisfies Psi(x_t)>=(u(n),2). An all-odd predecessor has the same Psi
as its endpoint and ordinary order at least its Psi, so cannot pay.
Any remaining word has its first zero after exactly d(z) odd steps and
is covered by (4). An empty word cannot pay either.

## Uniform sufficient guards

Put P=2^l, Q=2^t, B=5P+QJ. Choose the least r such that

    r>=1, r>=v-O, Q*3^r>4P,
    d=r+O-v, W=(Pn+B)/(Q*3^r).                      (6)

For an ordinary n with d(n)=2 and n=-5 modulo 2^t, the binary denominator
Q is already cleared by (4). The ternary guard is exactly

    n=-B/P modulo 3^r.                              (7)

When (7) holds, W is odd. The following strict threshold gives positivity
and a strict first-coordinate decrease:

    n>max((Q*3^r*1_{d=0}-B)/P,
          (4B-Q*3^r)/(Q*3^r-4P)).                   (8)

The first term requires W>0 if d>0 and W>1 if d=0, avoiding the zero
source. The second is precisely W<(n+1)/4. Larger r gives a ternary
subclass. Cases without strict leading contraction can still pay by the
additive terms and remain in (4); they are not excluded by (6).

The exact recursion for possible tail selection is

    H_b(V0)=H_b(V)-2^l b,
    H_b(V1)=3H_b(V)+2^l(b-1).                       (9)

It follows from the carry recursion. No theorem here forces a successful
branch of this recursion for a given n.

## Two literal classes beyond the cycle-prefix family

For n=-5 modulo 128 and 2187 | 512n+669, put

    W=(512n+669)/2187, z=128W-1.                    (C3)

The output word is 1^7 0011101100000000. Applying (3) with t=7 proves
T^23z=T^7n, where the input word is 1101101. The core W is odd.
The inequality W<(n+1)/4 is exactly n>489/139, which also suffices
for positivity. The ordinary witness n=507 gives z=15231, cores 127
and 119, and common endpoint 965.

For n=-5 modulo 16 and 2187 | 512n+237, put

    W=(512n+237)/2187, z=32W-1.                     (C9)

Now V=0010100011100 and t=4. Equation (3) gives T^18z=T^4n on input
word 1101. For every positive n satisfying the guards, W is positive odd
and W<(n+1)/4. The shadow witness n=134217723 gives z=1005497567,
cores 33554431 and 31421799, and common endpoint 226492409.

On n=8^N-5, odd N>=3, these guards are respectively N=3 and N=9
modulo 486. Indeed ord_(3^7)(8)=486. To see the order, write 8^2=1+63:
for any a divisible by 3, v3((1+a)^3-1)=v3(a)+1, while raising to an
exponent prime to 3 does not change v3((1+a)^m-1). Thus
v3(8^(2m)-1)=2+v3(m); odd exponents cannot give 1 even modulo 3.
The indicated exponent solves each guard, and uniqueness follows from
this order. The evidence checks the finite residue arithmetic directly.

**Controls and scope.** For the same C3 sources and clocks, native 3x-1
endpoints are (8681,106), and 5x+1 endpoints are (17732,2479). For C9
these pairs are (226492406,25165823) and (4682212917083,209715193).
Consequently these literal operations do not commute with the controls.
The normal form is affine arithmetic plus an original-source comparison;
it is no coverage theorem for any map. The negative signed cycle remains
an explicit input to the obstruction in L4546. All conclusions are at
[[theory/g2_divergence/L4548_original_inverse_tail_price/_index|the stated author-recorded scope]].
