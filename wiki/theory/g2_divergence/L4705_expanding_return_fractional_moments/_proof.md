---
name: theory/g2_divergence/L4705_expanding_return_fractional_moments/_proof
title: Proof of the expanding-return moment bounds
desc: A bounded stopped multiplier gives the ternary estimates, while a negative-power martingale forces the quinary half moment to diverge.
tags: []
sources: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T15:31:26Z
---

# Proof of the expanding-return moment bounds

***

Use independent fair bits solely to sum words: a word of length ell has
weight 2^(-ell). Set P_0=1, multiply P by a/2 on an odd bit and by 1/2
on an even bit, and stop at the first time tau with P_tau>1.
The terminal words are exactly C_a, and `1<P_tau<=a/2`. The normalized
forcing starts at S_0=0 and gains `1/(a P_j)` at an odd step j.
For a terminal word, S_tau=R(w). Therefore

$$\sum_{w\in C_a}\frac{R(w)^\eta}{p(w)}
=\mathbb E\left[\frac{S_\tau^\eta}{P_\tau};\tau<\infty\right].
\tag{1}$$

No ordinary integer realization is assumed in this identity.

## Ternary stopped multiplier

For a=3 the multiplier P is a nonnegative martingale. Starting at
0<z<=1, let

$$h(z)=\mathbb E_z[1/P_\tau;\tau<\infty].$$

For 1<z<=3/2 put h(z)=1/z. With
`m(theta)=((3/2)^theta+(1/2)^theta)/2`, strict concavity gives
`m(theta)<1` when 0<theta<1. In particular
`E_z[sqrt(P_j)]=sqrt(z)*m(1/2)^j`. Markov's inequality, summation in j,
and Borel--Cantelli imply P_j tends to zero almost surely. The stopped
process P_(j min tau) is bounded by 3/2. Dominated convergence thus yields

$$\mathbb E_z[P_\tau;\tau<\infty]=z.$$

On the terminal interval, `(4/9) P_tau<=1/P_tau<=P_tau`. Hence, including
the immediate-terminal extension,

$$\frac49 z\le h(z)\le z\qquad(0<z\le3/2). \tag{2}$$

The first odd bit crosses immediately, with probability 1/2. After a first
even bit the starting multiplier is 1/2, and the chance of ever crossing is
at most 1/2, by the nonnegative-martingale bound (or the stopped expectation).
Thus `Pr(tau<infinity)<=3/4`. Since P_tau>1, (1) with zero reward gives
`sigma<=3/4`.

## Infinite first moment

Condition on a live prefix of length j with P_j=z. If the next bit is odd,
the forcing increment is 1/(3z), and the new multiplier is 3z/2. Its total
contribution to the terminal weighted forcing, including every possible
continuation, is

$$\frac12\frac1{3z}h(3z/2)\ge\frac19.$$

Tonelli applies because all increments are nonnegative. The noncrossing
probability is at least 1/4, so

$$J_1\ge\frac19\sum_{j\ge0}\Pr(\tau>j)=\infty.$$

## Finite fractional moments

For 0<eta<1, subadditivity gives
`(sum_j u_j)^eta<=sum_j u_j^eta` for nonnegative increments.
Using the upper half of (2), the contribution of step j to this additive
majorant is at most

$$\frac12\frac1{(3z)^\eta}h(3z/2)
\le\frac{3^{1-\eta}}4 z^{1-\eta}.$$

The expectation over live prefixes is bounded by the unrestricted
expectation `E[P_j^(1-eta)]=m(1-eta)^j`. Summing this geometric series
proves the stated bound. Substituting eta=1/2 gives a value less than 13.
The additive majorant need not equal the fractional moment.

## Infinite quinary half moment

For a=5 the fair-bit mean log multiplier is `(1/2)log(5/4)>0`, so the
law of large numbers gives an eventual upper crossing from every positive
starting multiplier. Let kappa be the positive solution of

$$\frac{(5/2)^{-\kappa}+(1/2)^{-\kappa}}2=1.$$

Strict convexity, negative derivative at zero, and a value greater than one
at kappa=1/2 show that this solution is unique and `0<kappa<1/2`.
The process P^(-kappa) is a martingale.

Condition on an initial even bit, so P=1/2. For 0<epsilon<1/2, stop on
P>1 or P<=epsilon. Exit occurs almost surely: a sufficiently long run of
zeros or of ones leaves the fixed logarithmic interval, and disjoint trials
have a fixed positive chance of such a run. At upper exit P lies in (1,5/2];
at lower exit it lies in (epsilon/2,epsilon]. For fixed epsilon the stopped
martingale is bounded, so optional stopping is justified by dominated
convergence. If d is the probability of lower exit, then

$$2^\kappa\le 1+d\big((2/\epsilon)^\kappa-1\big).$$

It follows that `d>=c epsilon^kappa` with c>0 independent of small epsilon.
After lower exit, any intervening zeros only decrease P. The first subsequent
odd bit therefore adds at least `1/(5 epsilon)` to S. It occurs almost
surely, as does the eventual upper crossing, where `1/P_tau>=2/5`.
Remembering the initial probability 1/2 and using (1) gives

$$J_{1/2}\ge c'\epsilon^{\kappa-1/2}.$$

The right side tends to infinity as epsilon tends to zero. This proves the
quinary assertion and completes the author-recorded proof.

For the negative-sign map, B changes sign and |B| has exactly the same word
costs. The ternary moment argument alone therefore has no sign-sensitive
integer nonvanishing consequence; signed cycles remain compatible with it.
