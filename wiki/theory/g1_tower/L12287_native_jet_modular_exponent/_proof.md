---
name: theory/g1_tower/L12287_native_jet_modular_exponent/_proof
title: Keeping the prime-power residuals in the three-power identity
desc: Truncated Gauss valuations give a square divisibility constraint, which controls the full jet cokernel through the scalar Hankel exponent; an explicit family makes the square-root loss sharp.
tags: []
sources: []
created: 2026-10-29T11:20:00Z
updated: 2026-10-29T11:20:00Z
---

# Keeping the prime-power residuals in the three-power identity

This proves the [claim](_index.md). All congruences of series are
coefficientwise. The exponent of a finite abelian group is the least
positive integer annihilating every element.

## A modular three-power identity

Fix a prime p, a positive integer a, and an integer series F. Suppose
the first nonconstant coefficient of F modulo p occurs at s and k>=2s.
Let Q be an integer polynomial of degree at most k-1 with at least one
coefficient not divisible by p. Suppose that for j=1,2,3 there are
polynomials P_j of degree at most k satisfying

$$
 QF^j=P_j+O(z^{2k})\pmod {p^a}.
 \tag{1}
$$

Put h_j=[z^k]P_j. Degree and contact give, modulo p^a,

$$
 \begin{aligned}
 P_1^2-QP_2&=h_1^2z^{2k},\\
 P_1P_2-QP_3&=h_1h_2z^{2k},\\
 P_2^2-P_1P_3&=(h_2^2-h_1h_3)z^{2k}.
 \end{aligned}
 \tag{2}
$$

For example, the first difference has no coefficient below 2k
modulo p^a, its degree is at most 2k, and QP_2 has degree less
than 2k. This reasoning does not discard a nonzero multiple of p^a.

Insert (2) in the polynomial identity

$$
 Q(P_2^2-P_1P_3)
 =P_1(P_1P_2-QP_3)-P_2(P_1^2-QP_2).
$$

Cancellation of z^(2k), which is valid coefficientwise over
Z/(p^a), followed by (1), gives

$$
 Q B(F)=O(z^{2k})\pmod {p^a},\qquad
 B(Y)=h_1^2Y^2-h_1h_2Y+h_2^2-h_1h_3.
 \tag{3}
$$

Every coefficient of B is divisible by p^a. To prove this, suppose
instead that their least p-adic valuation is b<a. Divide B by p^b
and reduce modulo p. The resulting nonzero polynomial has degree at
most two. If its root at c_0 has multiplicity r, where 0<=r<=2,
its value at F has first nonzero coefficient at degree rs<=2s.
The first nonzero coefficient of Q modulo p has degree at most k-1.
Their product therefore has a nonzero coefficient at degree at most
k-1+2s<2k. This contradicts (3) after division by p^b.
Consequently

$$
 p^a\mid h_1^2,\qquad p^a\mid h_1h_2,\qquad
 p^a\mid h_2^2-h_1h_3.
 \tag{4}
$$

In particular v_p(h_1)>=ceil(a/2), with v_p(0)=infinity.
The proof works in characteristic two as well: the multiplicity of a
root of a nonzero quadratic remains at most two.

## A scalar Smith invariant bounds the full jet exponent

First suppose that the first nonconstant coefficient of F modulo p
occurs at s, k>=2s, and H_k is nonsingular. Write delta=v_p(h_k).
It suffices to use powers one, two and three in M_k; adding the fourth
power only makes the quotient smaller. The rational spanning argument
of [[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_proof|the cofinal rank proof]]
shows that this three-power module has full rank. Indeed, the first
nonconstant coefficient over Q occurs no later than s.

Let p^a be the exponent of its p-primary cokernel, with a>0.
There is a character onto Z/(p^a) represented by coefficients
lambda_l, 0<=l<2k. It is primitive modulo p and annihilates the
whole jet module. The low monomials give lambda_l=0 modulo p^a
for l<k; take those representatives to be zero. Set

$$
 Q(z)=\sum_{i=0}^{k-1}\lambda_{2k-1-i}z^i.
$$

Annihilation of z^b F^j, 0<=b<=k-2, gives (1), and

$$
 h_1=\sum_{i=0}^{k-1}\lambda_{k+i}c_{i+1}\pmod {p^a}.
$$

For the row vector lambda=(lambda_k,...,lambda_(2k-1)),
the scalar Hankel relations are

$$
 \lambda H_k=(h_1,0,...,0)\pmod {p^a}.
 \tag{5}
$$

By the definition of the largest Smith invariant, p^delta H_k^(-1)
has entries in the p-local integers. Multiplication of (5) by that
matrix shows that all entries of p^delta lambda have valuation at
least min(v_p(h_1),a). Primitivity makes their least valuation delta.
If a>delta, this implies v_p(h_1)<=delta. Equation (4) then gives
a<=2delta. If a<=delta, the same conclusion is immediate.
Thus the p-primary exponent is at most p^(2delta).

For a general prime, let

$$
 e=\min_{i\geq1}v_p(c_i),\qquad G=(F-c_0)/p^e.
$$

The minimum is finite because F is nonconstant. Let s_p be the first
index at which it is attained, and suppose k>=2s_p. The scalar
Hankel matrix of G is H_k/p^e, with largest Smith valuation
delta-e. The preceding argument bounds the three-power jet
cokernel for G by p^(2(delta-e)). Moreover its jet module satisfies

$$
 p^{3e}M_k(G;1,2,3)\ \subseteq\ M_k(F;1,2,3).
 \tag{6}
$$

For a generator z^b G^j, expand
p^(3e)G^j=p^((3-j)e)(F-c_0)^j. Constant centering preserves
every degree cap, and the monomial generators are included as well.
It follows that the p-primary exponent for F is at most

$$
 3e+2(\delta-e)=2\delta+e.
 \tag{7}
$$

To make the order threshold uniform in p, let s_0 be the first
nonzero nonconstant coefficient over Z. For primes not dividing
c_(s_0), e=0 and s_p=s_0. Only finitely many primes divide
c_(s_0); each of their minima is attained at a finite s_p.
Take k_0 to be twice the maximum of this finite collection of
indices and s_0, increased to at least two. Since e=v_p(g), (7)
for every prime proves that the complete cokernel exponent divides
g h_k^2.

## Transfer to the original image at the same order

Put N=2k, n=k+1 and A=Z[z]/(z^N). Let U_n contain the five
polynomial tuples with caps k on Q_0 and k-1 on the other Q_j;
let U_(n-1) have each cap lowered by one. Write T(P)=sum Q_jF^j
in A and

$$
 E(P)=(3^kQ_0(2/3),...,3^kQ_4(2/3)),\qquad
 B=\mathbb Z\times(3\mathbb Z)^4.
$$

The unrestricted evaluation image is B: the evaluation weights have
gcd one for Q_0 and gcd three for each other Q_j. Integer polynomial
division gives ker E=(3z-2)U_(n-1). Thus, if L is the full image
of contact tuples, there is an exact isomorphism

$$
 B/L\ \simeq\ T(U_n)/(3z-2)M_k.
 \tag{8}
$$

It sends E(P) to T(P) modulo (3z-2)M_k. A different representative
changes the jet by precisely that submodule. Its kernel consists of
images for which a representative can be corrected to contact.

Let d=g h_k^2. The exponent bound gives dA subset M_k. In A,

$$
 (3z-2)^{-1}=-\frac12\sum_{i=0}^{N-1}(3z/2)^i,
$$

so 2^N(3z-2)^(-1) has integral coefficients. Therefore
2^N d A subset (3z-2)M_k. Apply (8) to conclude
2^N d B subset L. Every contact order and degree cap is unchanged.
This is an inclusion of full integral image lattices, not a bound on
the coefficient norm of a representative.

## Sharpness of the modular head bound

Let t=p^h with h>=1, k=7, and set

$$
 F=\frac1{1-z}+t z^3+t^2z^7,\qquad
 Q=(1-z)^4(1+t z^2).
$$

Q is primitive, has degree six, and F first differs from its
constant term modulo p at degree one. Modulo t^2, for 1<=j<=4,

$$
 QF^j=(1-z)^{4-j}(1+t z^2)
       +jt z^3(1-z)^{5-j}\pmod {t^2}.
 \tag{9}
$$

The two displayed terms have degrees at most 6-j and 8-j,
respectively, so every coefficient at degrees 8,...,13 vanishes
modulo t^2. At degree seven, QF has coefficient
h_1=t+7t^2, hence v_p(h_1)=h. Taking a=2h attains the bound
ceil(a/2), and h_1 does not vanish modulo p^a. The fourth power
does not repair that loss.

This is a rational, nonliteral series control. Its coefficients are
nonnegative, but its rational value at 2/3 is positive, so it is not
the literal series of a positive integer source with value -C.
It refutes an algebraic replacement of the square divisibility by
complete modular vanishing, not an assertion on actual H1 sources.

## What the arithmetic bound does not supply

The result bounds a group exponent, not a Euclidean or coefficient
metric. It neither bounds h_k at the required cofinal orders nor
selects inexpensive representatives of the image classes in (8).
Even a known Smith form does not bound the norm of an integral
section. The actual integer-orbit consumer still requires an
affordable class whose original value is nonzero.

The proof is algebraic and does not exclude the native cycle or
negative-source controls. Rational cycles need not have cofinal
nonsingular Hankel matrices. No sign, positivity, or multiplier-three
height advantage was inferred from (7) or (8); in particular these
identities do not alter the negative base margin 2-log2(5) of the
five-map control. No real source-mass premise is used.
