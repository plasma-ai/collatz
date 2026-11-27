---
name: theory/g1_tower/L3332_confluent_contact_repair/_proof
desc: Truncated local inversion removes the whole cross-root multiplicity, with one complete integer reduction and unchanged full contact.
tags: []
sources: []
created: 2026-10-29T02:20:00Z
updated: 2026-10-29T02:20:00Z
---

# theory/g1_tower/L3332_confluent_contact_repair/_proof

***

All norms below are sums of absolute coefficients; the norm of a pair
is the sum of its two polynomial norms. Put D=BX-A and w=A/B.

## Simultaneous division

Choose a component f of U with f(w)!=0 and let g be the corresponding
component of V. In Q[X]/(D^t), f is a unit. Let P be the unique
representative of g/f of degree<t. Since det(U,V) is divisible by
D^t, the other component satisfies the same identity. Thus
V-PU is componentwise divisible by D^t. This also proves that P
does not depend on which nonzero component of U was used.

Write P=J/H in its unique primitive integer representation, H>0.
Gauss's lemma applies to the primitive polynomial D^t and gives

    W=(HV-JU)/D^t in Z[X]^2.                           (1)

Every numerator in (1) has contact order at least T. Since D(0)
is nonzero, division by D^t preserves that order over Q. The Q
component of the numerator has degree at most n+t-1, and the R
component has degree at most n+t-2. Thus W has grade at most n-1.
The exact determinant identity is

    det(U,W)=H det(U,V)/D^t.                           (2)

By the definition of t, its value at w is nonzero. Finally
norm(DZ)>=(B-A)norm(Z) for every polynomial Z, by the reverse
triangle inequality and norm(XZ)=norm(Z). Repeating this t times
on each component of (1) proves

    norm(W)<=(H norm(V)+norm(J)norm(U))/(B-A)^t.        (3)

No scalar relation at an intermediate repaired pair occurs in this
argument. When P=0, take H=1,J=0; the same proof applies.

## Integer jets and their complete content

Pad f and g to the same degree n. Define integers u_i,v_i, 0<=i<t,
by

    B^n f((A+Z)/B)=sum u_i Z^i mod Z^t,
    B^n g((A+Z)/B)=sum v_i Z^i mod Z^t.               (4)

Here u_0!=0. Put

    e_0=v_0,
    e_i=v_i u_0^i-sum_(l=1..i) u_l e_(i-l) u_0^(l-1),
    H_raw=u_0^t,
    J_raw(X)=sum_(i=0..t-1) u_0^(t-1-i) e_i (BX-A)^i. (5)

Indeed the coefficient c_i of g/f in the Z coordinate satisfies
u_0 c_i=v_i-sum_(l=1..i)u_l c_(i-l). Induction gives
c_i=e_i/u_0^(i+1), proving (5). The full reduction is

    g_conf=gcd(|H_raw|, all integer X-coefficients of J_raw),
    H=|H_raw|/g_conf,
    J=sign(H_raw) J_raw/g_conf.                       (6)

Use the X coefficients in (6), not merely the coefficients in powers
of D. The change of coordinates has diagonal powers of B and can
introduce additional common factors. The order-two jets
(u_0,u_1)=(3,0), (v_0,v_1)=(2,1) give D=3X-2 and
(H_raw,J_raw)=(9,6+3D), which reduce to (1,X). The gcd of
9,6,3 in the D coordinates is only3. Increasing the common padding
degree in (4) multiplies H_raw and J_raw by the same power B^t
per added degree; (6) removes it. The reduced object is unchanged.

For a crude upper bound let M=max(1,|u_i|,|v_i|). Induction in (5)
gives |e_i|<=2^i M^(i+1). Consequently

    H+norm(J)
      <=[M^t/g_conf] [1+sum_(i=0..t-1)(2(A+B))^i].    (7)

This is an upper bound using the actual complete gcd, not an
assertion that it is attained. Before that gcd, (4) only gives
M<=max(norm(f),norm(g)) n^(t-1) B^n for n>=1. In the balanced
three-map stage, t n log2 B has leading term t log2(3) kT.
Thus the unreduced bound does not pay the much smaller available
margin. This failure of a bound is not a lower bound on (6).

The raw polynomial numerator in (1), any common polynomial
coefficient factor of W, and the two coefficients of its specialized
original-bank form have separate contents. Each may be reduced,
but none may be substituted for another.

## Application to the prescribed clock

For a selected short space in L10760, choose a pair whose cross has
the minimum D multiplicity among all crosses. L10759 bounds it by20.
If U(w)=0, first divide both components of U by their largest common
power D^h. This costs no coefficient growth, decreases grade and
preserves contact. The cross multiplicity decreases by h. If it is
then zero the pair is already separated; otherwise (1) applies to
this initial normalized pair, even if V(w)=0.
Only one such pair at each selected stage is required. At an already
root-free stage take Lambda=1 and keep its pair.

Let Lambda=H+norm(J). Its two output vectors U,W have grade at
most the original n and norm at most Lambda times the original
pair bound. In the complete original-bank construction of L10760,
the guaranteed margin is therefore at least

    gamma kT+O(T)-log2 Lambda,
    gamma=(8-5log2(3))/3-1/42>1/840.                 (8)

The O(T) constants are uniform for bounded t. Thus log2 Lambda=o(kT)
suffices, as does a limsup of log2 Lambda/(kT) strictly below gamma.
Equation (2) makes the specialized coefficient vectors independent.
They cannot both vanish at one fixed rational bank. Complete
specialized coefficient-gcd division only improves valuation minus
logarithmic coefficient height. The integer-value contradiction of
L10760 now applies with every original prefix retained.

This is a sufficient condition, not a proof of the required bound.
It removes the need to assume bounds for a succession of newly
created pairs. It does not remove the all-order arithmetic content
problem for the initial selected short space.

## Why zeroth-order data and relation size are different issues

Start with any integral contact pair U,V whose cross is nonzero at w.
For an arbitrary positive integer N put

    V_N=(1+N D)U+D^2 V.                              (9)

Its cross with U has multiplicity exactly2. The reduced proportionality
at w is1, but its unique confluent polynomial is J=1+ND,H=1.
Its height grows without bound with N. Thus a cheap zeroth-order
relation does not imply a cheap full confluent relation.

On the other hand (1) returns W=V exactly in (9), independently of N.
Large Lambda is therefore not an obstruction to a cheap actual
quotient: exact coefficient cancellation can outperform (3). The
example makes no assertion that V_N belongs to the shortest selected
tuple. It refutes only an inference from zeroth-order data, and any
claim that a small Lambda is necessary for a paid repair.

A less trivial denominator test takes

    U_t=(1+X)U+D^t V, V_t=U.

Here H=(A+B)^t and
J=B sum_(i=0..t-1)(-D)^i(A+B)^(t-1-i). These are already primitive:
the leading coefficient of J is (-1)^(t-1)B^t and gcd(A+B,B)=1.
The identity (1+X)J=H+(-1)^(t-1)D^t gives

    W=(-1)^t U-JV.                                   (10)

For fixed t<=20 this construction costs O(k) logarithmic height at
the stage clock. It tests nontrivial complete denominator reduction,
rather than only an integral quotient polynomial.

## Controls and remaining scope

The argument is algebraic for every rational G. It transports to
a=3,eta=-1 and a=5,eta=1. The positive leading coefficient in (8)
is three-specific; the corresponding five-map coefficient is negative.
Exact retained tests at T=255,1023 and t=20 give full-prefix margin
lower bounds respectively (1364,541) and (9014,8124) for U_t,W,
for either three-map sign. The five-map pairs give (-3086,-4288)
and (-8524,-9824). These finite margins are not asymptotic premises.
The constructed pairs can have higher grade than their retained seed
pairs; every finite bank calculation uses the actual grade.
The tests also retain the admissible seed-seven root
Delta(s)=9(s-7)/4096 at s=7,M=1,Y=8.

The theorem supplies no short-contact acquisition for an arbitrary
H1 word. In the arbitrary-source normal-cut route, monomial crosses
already solve the algebraic root problem; complete primitive height
remains missing there. No nonlinear moment, normalized affine tail
or stage-symbol polynomial family is identified with another.
