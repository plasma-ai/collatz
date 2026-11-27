---
name: theory/models_computation/annular_gluing/L9296_simple_excursion_price/_proof
title: "Proof of the simple excursion prices"
desc: "Native block charges and falling-tail compensation yield the required endpoint loss."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Proof of the simple excursion prices

***

Write x=2^A/3^t, E=C/3^t and xn=p+E. A complete block
1^(ell-1),b contributes x_start[1-(2/3)^ell] to E.
A finite first-descent excursion has no repeated state before its endpoint.
Thus each noninitial, nonterminal block boundary is an odd integer at least p+2.

For at most three blocks, the first contributes less than 1 and, if
nonterminal, leaves x<(p+1)/(p+2)<1. The second makes E<2 and,
if nonterminal, leaves x<(p+2)/(p+2)=1. The third makes E<3.
For L=floor(log2(p+1)), the bound n_s+1<=(3/2)^s(p+1) gives
ell<=s+L at the next block. The first k blocks therefore take at most
(2^k-1)L steps. For p>=63, k<=3 gives sigma<=7L<=p.
Since q<=p-2,

    p^3-x_sigma q^3=p^3-(p+E_sigma)q^2
      >p^3-(p+3)(p-2)^2=p^2+8p-12>p sigma.

For the single-rise class put u=(2/3)^r. The initial rise contributes
1-u. During the tail every valuation a>=2 gives

    Delta E=x/3<=Delta x,  n_next-1<=(3/4)(n-1).

Immediately before the last step, with coefficient v and carry E_-,

    E_-<=1+v-2u,  v<=(p+E_-)/p,
    E_-<=2p(1-u)/(p-1)<2p/(p-1).

The last increment of E is v/3 independently of the exit valuation.
For p>=5, E_sigma<(7p+1)/(3(p-1))<=3. For p=3 its exact path
3,5,1 gives E_sigma=5/9. No division by q-1 is used.
Integrality gives r<=L-1. At the peak, n_peak-1<2^r(p+1), and
(3/4)^3<1/2 forces descent within 3(r+2) falling steps. Thus
sigma<=4r+6<=4L+2<=p for p>=63. The preceding cubic inequality applies.

For odd 3<=p<63 the native scan supplied by
[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290]]
checks CP directly. The shared evidence also replays 1289 single-rise
sources with r<=128 and specified falling patterns, and 74256 one/two-block
words. Those samples check the constructions; the argument above supplies
the unbounded parameters.

The integer two-unit endpoint gap and the bound on v2(n+1) are essential.
A valuation-2 step of native 5n+1 need not satisfy the falling inequalities.
The unrestricted claim E_sigma<3 is false at p=71, q=61, sigma=32,
A=51, where E_sigma=5795355226319417/1853020188851841>3.
The 63-to-61 and 27-to-23 excursions have twelve and fifteen blocks,
so automatic coverage by three blocks is false.

## Verification record

Author-recorded proof with the indicated finite native dependency. No
independent review or formal verification is claimed.
