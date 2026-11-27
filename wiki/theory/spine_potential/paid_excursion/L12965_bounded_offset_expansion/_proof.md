---
name: theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_proof
title: "L12965: Bounded offsets and uniform coefficient expansion"
desc: "Bounded offsets and uniform coefficient expansion."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12965: Bounded offsets and uniform coefficient expansion

***

For either branch, direct substitution gives

    t_(u+1)+3/4=(lambda_(u+1)/lambda_u)(t_u+1/2).

Divide by t_u+3/4 and telescope over the entire interval. This proves
the identity, including its two endpoint factors. Each product factor
is 1+1/(4t_v+2). If 0<t_v<=T, it is at least
rho=1+1/(4T+2), and the endpoint ratio is at least
(3/4)/(T+3/4). This proves the forward bound.

Conversely, for canonical even tails and the stated uniform expansion,

    t_u <= sum_(k>=0) C^-1 rho^-k
        = 1/[C(1-rho^-1)].

This proves the equivalence. For arbitrary freely prescribed offsets
the canonical-tail hypothesis cannot be dropped from the converse.

## Consequences and original-source scope

For a native positive original, t_u=Gamma lambda_u-x_u-1. A bounded
positive offset sequence forces exponential lambda and hence x growth
when Gamma=m+1+t_0>0. It does not show that the original had no early
coefficient dip. Only when sigma(m)=infinity does it imply a linear
lower bound for the live Pi_m(H), by using the last multiple of four
before H. A source with an early dip retains a finite live set.

There is a word-count consequence, not an integer-slice exclusion.
For a length-n word permitting 0<t_u<=T throughout, put
p_T=log(2rho)/log 3. The lower coefficient bound gives
o_n>=p_T n-O_T(1). Since p_T>log_3 2>1/2, the binomial upper-tail
bound gives upper word entropy at most H_2(p_T)<1. To see the bound
without a limit exchange, fix 1/2<p<p_T; for all large n use
sum_(j>=pn) binom(n,j)<=2^(H_2(p)n), obtained by multiplying by
(p/(1-p))^(j-pn), and then let p increase to p_T. No equality of
actual entropies or exclusion of specified integers follows.

For native multiplier a>2 with shifted offset
t=Gamma lambda-x-1/(a-2), put s=a/[2(a-1)(a-2)] and
delta=1/[2(a-1)]. Both branches give
t'+s=(lambda'/lambda)(t+s-delta). Native five therefore has s=5/24
and delta=1/8. This is still a lower expansion identity, not an
upper bound or exclusion. Negative expanding native-three cycles
satisfy the algebraic identity with Gamma=0 as well.
