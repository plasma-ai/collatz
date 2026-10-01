---
name: theory/g2_divergence/b1/L53_relabeling_covariance/_proof
title: Proof of L53 (relabeling covariance of counting floors)
desc: |
  Proof of L53 (relabeling covariance): three exact steps -- the
  pullback of [1, N] under a strictly increasing phi is an exact
  initial interval [1, L(N)]; bounded linear distortion gives
  L(N) >= N/(2 lambda) above the threshold; the floor fires at
  L(N) and re-anchors at phi(q) via phi(q) >= q. No computation is
  load-bearing.
tags: []
sources: []
created: 2026-07-23T21:22:33Z
updated: 2026-07-23T21:22:33Z
---

# Proof of L53 (relabeling covariance of counting floors)

***

Setting as in the
[[theory/g2_divergence/b1/L53_relabeling_covariance/_index|claim statement]]:
phi: Z_{>=1} -> Z_{>=1} strictly increasing with
|phi(n) - lambda n| <= Delta for all n (lambda >= 1, Delta >= 0);
q in Z_{>=1}, c in (0, 1], theta in (0, 1]; S a subset of Z_{>=1}
with #(S cap [1, x]) >= c (x/q)^theta for all real x >= q. No inputs
are consumed: the three steps below are elementary counting.

## Step 1: exact pullback

phi is strictly increasing, so its values phi(1) < phi(2) < ... are
distinct and ordered, and for any real N: phi(n) <= N iff n <= L(N),
where L(N) := #(phi(Z_{>=1}) cap [1, N]). Hence the pullback of
[1, N] under phi is the EXACT initial interval [1, L(N)], and

    #(phi(S) cap [1, N]) = #(S cap [1, L(N)])        (exact;
    phi is injective, so relabeled elements are counted once).

## Step 2: distortion controls L(N)

From phi(n) <= lambda n + Delta: every integer
n <= (N - Delta)/lambda has phi(n) <= N, so
L(N) >= (N - Delta)/lambda - 1 = (N - Delta - lambda)/lambda. For
N >= 2 lambda (q + Delta + 1), using lambda >= 1:
Delta + lambda <= lambda (Delta + 1) <= lambda (q + Delta + 1)
<= N/2, hence

    L(N) >= (N - N/2)/lambda = N/(2 lambda) >= q + Delta + 1 > q.

## Step 3: apply the floor and re-anchor at phi(q)

L(N) > q lets the hypothesis floor fire at x = L(N):

    #(S cap [1, L(N)]) >= c (L(N)/q)^theta
                       >= c (N/(2 lambda q))^theta,

using Step 2 and the monotonicity of t -> t^theta. A strictly
increasing phi: Z_{>=1} -> Z_{>=1} satisfies phi(n) >= n (induction),
so phi(q) >= q and 1/q >= 1/phi(q), giving

    c (N/(2 lambda q))^theta >= c (2 lambda)^(-theta)
    (N/phi(q))^theta.

Chaining with Step 1:

    #(phi(S) cap [1, N]) >= c (2 lambda)^(-theta) (N/phi(q))^theta
    for all real N >= 2 lambda (q + Delta + 1).   QED

## Remarks

1. **Exponent verbatim, constant rescaled.** "Transfers verbatim"
   means the EXPONENT theta is preserved; the constant and threshold
   are rescaled by the distortion (c -> c (2 lambda)^(-theta),
   threshold 2 lambda (q + Delta + 1)). Since 2 lambda >= 1 and
   theta <= 1, the degradation factor obeys
   (2 lambda)^(-theta) >= 1/(2 lambda).
2. **Nothing dynamical enters.** The proof touches only the order
   structure of Z_{>=1} and the two displayed hypotheses on phi and
   S. This is what makes the lemma a fence: any input transported
   solely through counting/order structure transports through phi,
   so an input that distinguishes the genuine system from a
   relabeled fake must consume more than counting/order structure.
