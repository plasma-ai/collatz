---
name: theory/g2_divergence/L4806_signed_source_phase_reversal/_proof
title: "Signed source corrections reverse across full shallow cuts \u2014 proof"
desc: "Exact moment and Bernstein certificates on source 18 show C7<C4<0<C8 throughout the full regularization interval, while both forcing endpoints remain fixed."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# Signed source corrections reverse across full shallow cuts — proof

This proves [[theory/g2_divergence/L4806_signed_source_phase_reversal/_index|L4806]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## Exact resonance counts

For integer r>=0, let

    Delta_r(N)=int_(s,u)|F_N|^(2r)-int_(s,u,v)|P_N|^(2r).

Expand each moment into two ordered r-tuples. The first moment counts
agreements of their time and x sums; the second also requires agreement of
their A sums. All coefficients are positive integers, so

    Delta_r(N)>=0,   Delta_1(N)=0,
    Delta_2(N)=E4(N)-(2N^2-N).                                (D7)

The extra relations are exactly those restored by the ordinary-source
specialization. For fixed r these counts are nondecreasing in N: scaling all
old A exponents by two changes no old equality, and new tuples add relations.

For 0<=lambda<N^(-2), uniform convergence of the logarithmic Taylor series
on both tori gives

    C_N(lambda)=sum_(r>=2) (-1)^r lambda^r Delta_r(N)/r.       (D8)

All the resonance counts are nonnegative, but their logarithmic contributions
alternate. That is a concrete obstruction to positivity, not a reason to
remove the odd terms. The coefficients are computable exactly without phase
quadrature.

## One complete source

Take n=18. Its first four states and terminal are (18,9,14,7;11),
and its lifted exponents are (16,8,12,6;9). Its preperiod is 13 and
period is 2. The full pd cuts 4,5,7,8 have depth at most two; this is
checked on the entire periodic completion, using its maximum depth to
bound the necessary horizon. A pd cut k means
v2(x_(k+h)+1)<=v2(x_k+1)+floor(2h/3) for every h>=0.

The relation lattice in the first four positions has rank one and primitive
vector (-6,5,8,-7). Its coordinate sum, time pairing and state pairing
are zero, whereas its lifted pairing is -2. Its two masses equal 13.
Consequently Delta_r(4)=0 for r<13 and
Delta_13(4)=2*binomial(13,6)*binomial(13,5)=4416984.
The extra phase has nonzero determinant 4 after removing its initial
monomial; this also checks that the lifted law is the three-phase sum law.

At N=5, exact ordered-multiset enumeration gives Delta_r=0 for r<13
and Delta_13=133981848. Thus C_5(lambda)-C_4(lambda) has leading term
-(129564864/13)*lambda^13. At N=7, Delta_2=0 and Delta_3=54;
at N=8, Delta_2=12. These are exact integer computations reproduced
by the evidence entry point. They already forbid local positivity
throughout a small regularization interval.

## Global signed resummation

The Taylor series (D8) must not be evaluated at lambda=1 once N>1. Nor may
one use lambda_N=O(N^(-2)) as the supplier: that regularization makes the
mass trivially small and loses the nonzero limiting normalization needed by
the consumer. This is an exact uniformity gap.

Two globally valid forms retain all orders:

    C_N = integral_0^infinity e^(-t)
          [E exp(-t|F_N|^2)-E exp(-t|P_N|^2)] dt/t,           (D10)

and

    C_N = integral_0^1
          [E(1+lambda|F_N|^2)^(-1)
           -E(1+lambda|P_N|^2)^(-1)] d lambda/lambda.         (D11)

At zero the apparent singularities are removable by the equal second
moments. These are signed nonlinear expressions, not termwise-positive
budgets. They allow a moment-based resummation rather than an invalid Taylor
substitution.
## Moment quadrature with a signed remainder

Let X=|F_N|^2/N or |P_N|^2/N, and let mu_r=E X^r, computed exactly by grouping
ordered tuples as in (D7). From mu_0,...,mu_(2m), solve the rational systems
for the monic degree-m polynomials orthogonal for mu and for x*mu.

Their nodes and weights give the following rigorous bounds for
f(x)=log(1+N*x), x>=0:

* Gauss with m nodes is an upper bound. Its degree-(2m-1) Hermite
  interpolant has error f^(2m)(xi) product(x-node)^2/(2m)!<=0.
* Radau with node 0 and m other nodes is a lower bound. Its degree-2m
  interpolant has error f^(2m+1)(xi) x product(x-node)^2/(2m+1)!>=0.

Exactness through those degrees follows by division by the orthogonal
polynomial, or by x times it for Radau. The remainder is matched by the
weights. The nodes are positive and simple because the moment measures have
infinite support in a positive interval; the usual sign-change argument for
an orthogonal polynomial proves this directly. Weights are positive because
the quadrature is exact on the square of each Lagrange cardinal polynomial.
These observations supply the complete error argument, not an empirical
quadrature convergence test.
## Exact rational signs on the whole interval

Write Y_N=|F_N|^2 and Z_N=|P_N|^2, and put

    D_N(lambda)=E(1+lambda Y_N)^(-1)
                  -E(1+lambda Z_N)^(-1).

Thus lambda*C_N'(lambda)=D_N(lambda). This is the same signed quantity as
(D11), not an independent-phase replacement of F_N.

For a positive measure with exact moments mu_j and monic orthogonal
polynomial p_m(x)=sum_(i=0)^m p_i x^i, form

    Q(lambda)=sum_(i=0)^m (-1)^i p_(m-i) lambda^i.

Its coefficients are positive: its roots are the negatives of the
reciprocals of the positive quadrature nodes. If p_m is orthogonal for mu,
the Gauss resolvent is the rational function P/Q, where

    P_k=sum_(i=0)^k Q_i (-1)^(k-i) mu_(k-i),   0<=k<m.

If p_m is orthogonal for x*mu, the left-Radau resolvent instead retains
0<=k<=m. The Gauss expression is a lower bound and the Radau expression an
upper bound for E(1+lambda Y)^(-1), lambda>=0. Their Hermite remainders have
respectively the signs of the even and odd derivatives of (1+lambda x)^(-1).
The exactness and positivity arguments are given above. This direct
rational construction eliminates numerical root evaluation for the sign
comparison.

Use the raw integer moments of Y and Z in these rational expressions. The
numerator of a difference of the appropriate upper and lower bounds is a
rational polynomial. After removing its vanishing power of lambda, expand
it in the Bernstein basis on [0,1]. A polynomial with all positive Bernstein
coefficients is positive throughout that interval. This is an exact rational
certificate, not a mesh check. All denominators are positive.

The shared evidence reconstructs the moments and certifies:

* n=18,N=4: D_4(lambda)<0 for every 0<lambda<=1, using order 24.
* n=18,N=7: D_7(lambda)<0 for every 0<lambda<=1, using order 8.
* n=18,N=8: D_8(lambda)>0 for every 0<lambda<=1, using order 8.
* D_7(lambda)<D_4(lambda), and D_8(lambda)>D_4(lambda), throughout that
  same interval, by the corresponding rational upper/lower differences.

Every sign polynomial needed only one Bernstein interval: all of its
coefficients already had the required strict sign. No adaptive quadrature
or floating-point sign was used. Since all C_N vanish at zero, integration
proves

    C_7(lambda)<C_4(lambda)<0<C_8(lambda),  0<lambda<=1.       (P1)

These are full-pd cuts of one complete ordinary source. The entire-interval signs follow by integrating D_N(lambda)/lambda from zero. The source and terminal monomials have not been changed.

The certificate uses exact integer moments through order 48 at N=4 and
order 16 at N=7,8. For each rational comparison the numerator, after
removing its initial power of lambda, has strictly positive Bernstein
coefficients already on [0,1]. The code reconstructs every coefficient;
no mesh, floating sign, or stored success establishes this assertion.

For source 18 at N=8, the same order-eight moment rules and 256-bit ball
arithmetic enclose the logarithmic quadratures as follows:

    1.81992851598 < M_8 < 1.82451385140,
    1.85810300811 < W_8 < 1.86171149122,
    0.03358915672 < C_8 < 0.04178297524.

An order-eight upper bound for M_4 further certifies M_8-M_4>0.447.
Thus repayment of the negative correction does not pay the whole mass
growth. All numerical endpoints above are strict certified enclosures;
the all-interval sign proof itself is entirely rational.
