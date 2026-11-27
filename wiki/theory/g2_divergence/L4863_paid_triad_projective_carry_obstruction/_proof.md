---
name: theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/_proof
title: An originally paid triad has unbounded projective carry — proof
desc: Complete argument, hypotheses and limitations of the claim.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# An originally paid triad has unbounded projective carry — proof

***

For actual parities e_x,e_m,e_y the identity y=A x+B m+C
propagates by

    A'=3^(e_y-e_x) A,  B'=3^(e_y-e_m) B,
    C'=(3^e_y C+e_y-A'e_x-B'e_m)/2.                    (1)

Set b=B m+C. Substitution of the actual next m into (1) cancels
every e_m term and yields

    b'=(3^e_y b+e_y-A'e_x)/2.

This is exactly the old two-source residual. Independent information
about the actual third orbit is needed to obtain an additional bound.
Starting (x,M,y)=(1,1,2) gives C=-1/3 after one step;
(1,3,4) gives C=1/3 after five. Neither fixed sign is available.

## A complete original counterfamily with M=1

Let k>=3 be odd. Choose arbitrarily large L>=4k+20 with

    2^L(2^k-1)=992 modulo 3^7.

Here 2^k-1 and 992 are ternary units, and 2 generates the units
modulo 3^7, so the required exponents exist. Put

    x_0=2^L(2^k-1)-1,
    n=(2^11 x_0-2219)/3^7,
    h=(n-1)/2.

The congruence makes n integral: 2219*2^(-11)=991 modulo 3^7.
It is positive and odd, and its literal prefix P=11111011000 has
endpoint x_0. The full original h has prefix 1111001101 with
endpoint y_0=x_0+1. Thus both originals and the third original
M=1 are fixed before the comparison starts; h<n and M<n.

The input x has L initial odd steps, reaching
x_L=3^L(2^k-1)-1. The output y has L even steps followed by k
odd steps, reaching y_(L+k)=3^k-1. Let s be the input odd count
in its actual k steps after time L. Since the M=1 orbit alternates
odd and even, at t=L+k equation (1) gives

    A_t=3^(k-L-s),
    B_t=3^(k-ceil((L+k)/2)),  m_t in {1,2}.

Let C_w be the input carry of those last k steps. It lies between
zero and 3^k-2^k, the carry of the all-one word. Substitution into
the exact input branch gives

    C_t=(3/2)^k-1+epsilon-B_t m_t,
    epsilon=3^(k-L-s)(3^s-C_w)/2^k,
    abs(epsilon)<=2*3^(2k-L)/2^k.

The chosen lower bound on L implies A_t+B_t<1 and
abs(epsilon)+2B_t<1. Therefore C_t>(3/2)^k-2>0 and

    C_t/(1+A_t+B_t)>((3/2)^k-2)/2 -> infinity.

Every homogeneous prefix multiplier of P is at least one. The next
L odd steps add (3/2)^L; the following k arbitrary steps lose at
most 2^k. Since (3/2)^L>=2^k, every original prefix through
11+L+k still has multiplier at least one. Positive additive carries
then prove the entire displayed original floor.

This refutes any K depending only on the originally paid M, even
under that finite floor. At input time eleven there is an L-long
odd run, so D_n(0)>=3L-22. The family does not refute an estimate
using complete input depth, or an eventual estimate on a single least
divergent H2 source. Merely naming the third orbit supplies no such
estimate, but these counterexamples do not exclude every use of it.
