---
name: theory/g2_divergence/L4845_original_joining_and_window_controls/_proof
title: "Proof of L4845"
desc: "Author proof of L4845 with its exact quantifiers and limitations."
tags: []
sources: []
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:51:41Z
---

# Proof of L4845

***

All integrals are normalized Haar integrals on the original two-torus.
For source27,N61, exact Fourier coefficient counting gives

    x_61=53, d_61=1, o_61=39, e_61=22,
    integral Z_F=integral Z_Q=61,
    integral Z_F^2=5709, integral Z_Q^2=5705,
    0<=Z_F<=39^2+22^2=2005.

Every later depth is at most1. The finite complete-orbit checker therefore
certifies full pd, and390>374 gives the strict count. With lambda=4^-12,
the identity

    lambda z/(1+lambda z)=lambda z-lambda^2 z^2
                          +lambda^3 z^3/(1+lambda z)

implies

    W_12(Z_Q)-W_12(Z_F)
      >=4lambda^2-2005*5709lambda^3
      =55662319/4722366482869645213696>3lambda^2.

The positive remainder for Z_Q was retained, and the negative one for
Z_F bounded above by lambda^3*2005*5709. No quadrature is used.

## The complete scale banks

If Y=|F_B|^2 or |Q_B|^2, then integral Y=B by time orthogonality. Put
E_B=integral Y^2. Cauchy-Schwarz and concavity give

    B^2/(B4^r+E_B)<=W_r(Y),
    W_r(|F_A|^2), W_r(|Q_A|^2)<=A/(4^r+A).

Hence for either bank and R>=3 its increase has lower bound

    sum_(r=3)^R [B^2/(B4^r+E_B)-A/(4^r+A)]-A/(3*4^R).       (1)

The last term pays every omitted old-bank scale. Omitted new-bank terms
are nonnegative. L4823 gives E_B=2B^2-B+4P_B, calculated separately
for F and Q with their actual endpoint. Formula(1) consequently includes
all births and old/new cross terms.

The following exact witnesses are retained as source integers and cut
indices, not as a cached search result. The checker recomputes their
complete orbits, full-pd conditions, all intermediate strict counts,
fourth moments and rational bounds.

| Charge | n | A,B | Bank lower bound | Charge upper bound | R |
| --- | --- | --- | --- | --- | --- |
| log sigma ratio | 27 | 5,48 | S_Q increase >39/100 | <42/1000 | 16 |
| log sigma ratio | 703 | 12,61 | S_Q increase >34/100 | <9/10000 | 16 |
| log sigma ratio | 63728127 | 33,97 | S_Q increase >1/5 | <1/4000000000 | 16 |
| geometric | 27 | 36,56 | both increases >8/1000 | <36/10000 | 18 |
| geometric | 703 | 45,80 | both increases >25/1000 | <7/1000 | 18 |
| geometric | 63728127 | 125,376 | both increases >15/1000 | <62/10^9 | 18 |
| geometric | 2081751768559 | 172,644 | both increases >13/1000 | <27/10^10 | 18 |

For the logarithmic charge use the rational bound
log(sigma_B/sigma_A)<=sigma_B/sigma_A-1. The ratio is at least1:
sigma_t is unchanged by an even step and increases by2^t/3^(o_t+1)
at an odd step. For the other charge use its exact geometric sum

    (n+1)sum_(A<=t<B)(3/4)^t
      =4(n+1)(3/4)^A[1-(3/4)^(B-A)].

In the last row E_F,B=E_Q,B=828828=2*644^2-644, so both collision
counts are zero. Collision counts are nonnegative and nondecreasing
under prefix extension. Thus they vanish at every earlier prefix too,
and a potential that is only a function of this count has zero change.

## Quantifiers and controls

All these histories are bounded complete integer orbits, not hypothetical
divergent H2 histories. Finite checks of the strict count do not imply
that count eventually forever. The exact full-pd test checks the prefix
through the cycle and one full repetition; subsequent repetitions have
the same depths and a larger right side. The binary-horizon and all-future
conditions therefore have their stated meanings.

A source-dependent finite head or permanent C(n,V) can absorb any of
these finite increases. The geometric witness shows that the genuine
ternary resolution factor3/4 is not by itself a drift bound. The quinary
factor5/4 is not summable, but that distinction does not rescue the
proposed ternary bound. Signed positive cycles remain permitted. Nothing
here asserts a converse to the fourth-moment lower bound or excludes the
signed estimate with actual conditional denominators.
