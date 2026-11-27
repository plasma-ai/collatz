---
name: theory/g2_divergence/L4846_coherent_lift_relation_counts/_proof
title: "Proof of L4846"
desc: "Author proof of L4846 with its exact quantifiers and limitations."
tags: []
sources: []
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:51:41Z
---

# Proof of L4846

***

The affine lift identity in L4823 is

    x_t(n+2^N m)=x_t(n)+2^(N-t)3^(o_t)m, 0<=t<=N.

This proves the specialization statement, with every original time and
spatial phase retained. Expanding the two kth powers and integrating
characters counts pairs of ordered k-tuples. The three-torus integral
imposes the additional equality of b sums. Subtracting this subcollection
proves rho_k>=0 with exactly the meaning stated. Time sums force equal
indices when k=1, so rho_1=0 and both first moments are N.

For every h>0 and t+h<N,

    b_(t+h)-b_t
      =2^(N-t-h)3^(o_t)[3^(o_(t+h)-o_t)-2^h].

The bracket is odd. Its2-adic valuation is consequently N-t-h, which
is different for different starts at the same lag. There are no equal
same-lag displacements in the augmented coordinates. Parseval gives
B_2=N^2+N(N-1)=2N^2-N. The original fourth moment of L4823 then gives
rho_2=4P_N, including histories with repeated spatial states.

Upon passing from N to N+1, every old b_t is multiplied by2. Each old
source-specific relation stays such a relation, and the new ones add
nonnegative counts. This proves monotonicity in N. To prove
rho_(k+1)>=N rho_k, append the same index i to both ordered k-tuples.
The b-sum difference is unchanged. The original tuples and i are
recovered by deleting their last entries, so the resulting N injections
have disjoint images. No multinomial factor is discarded.

Cauchy-Schwarz applied to the comparison density with mean N and second
moment2N^2-N gives the lower resolvent bound. Concavity of
lambda y/(1+lambda y) gives the upper bound. For any fixed lower scale,
summing these bounds over lambda=4^-r shows that the comparison bank is
of order log N. It is not an already bounded supplier.

Both squared moduli are at most N^2. If lambda N^2<1 their geometric
expansions converge absolutely and uniformly, so termwise integration
gives the stated signed series. Its coefficients are nonnegative rho_k,
but their signs in the series alternate. Positivity of the coefficients
therefore does not prove a favorable sign of the correction.

For each fixed N, a continuous function of(s,u,v) integrated on v=u^m
tends, as m tends to infinity, to its full three-torus integral. To see
this, approximate uniformly by a finite Fourier polynomial. A character
s^i u^h v^j restricts to s^i u^(h+mj); eventually its mean vanishes
unless i=h=j=0. This explains the comparison as a coherent lift limit
without making a claim uniform in an arbitrary allowance C(n+2^N m,V).

All the combinatorial arguments hold with another odd multiplier in
the slopes. Thus they alone supply no ternary/quinary distinction.
The evidence retains the quinary prefix, signed cycle, pure-halving
prefix and power-of-two completion controls. Their differing moment
values do not change the original-source or endpoint quantifiers.
