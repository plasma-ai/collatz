---
name: theory/models_computation/growing_burst_arithmetic/L8201_binary_block_directional_price/_proof
title: "Proof of L8201"
desc: "Literal block offsets give exact real growth, normalization and the native price lower bound."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8201

***

The offset for a shortcut word satisfies B_0=0 and
B_(j+1)=3^epsilon_j B_j+epsilon_j 2^j. Each specified word has five
odd and two even steps. Applying this exact recurrence gives

    M0=1101110: 128x'=243x+287,
    M1=1110110: 128x'=243x+251.

All offsets are positive. With rho=243/128>1, iteration yields

    x_r>=rho^r n_0,
    (128/243)^r x_r
       =n_0+(1/243)sum_(h<r)b_h(128/243)^h
       <=n_0+287/(243-128).

At a block boundary S_(7r)=5r, so the last expression is C_(7r).
The native normalization C_j is nondecreasing at each step, with
strict increase on each odd step. Every j lies before a later block
boundary, hence n_0<=C_j<=n_0+287/115 for all j. This is a direct
block identity, with no reciprocal-sum theorem imported.

Within a block, each shortcut step multiplies a positive state by at
least 1/2. Therefore, for j=7r+h, 0<=h<=6,

    n_j>=2^(-h)x_r>=rho^r n_0/64.

It follows that n_j tends to infinity and that the quantities of L8199
satisfy

    mu_N>=n_0 rho^floor((L+1)/7)/64,
    R_N<=(n_0+287/115)/n_0.

Insert these estimates into L8199's finite exact price inequality.
This proves the displayed lower bound, whose right side grows
exponentially in L for the unchanged source.

If L8200 held, its bounded-price alternative would be impossible at
all sufficiently large selected scales. Its remaining joint-rank
alternative forces eventual cyclicity by the unconditional rank,
gluing and rigidity part of L8199. The block growth just proved rules
out cyclicity. Hence the conditional exclusion uses no L6000 premise.
The missing BQ upper price itself remains open, including on this class.

The paired chart also fits after one block, with an explicit retained
source transformation. Since every following block starts with two
odd bits, x_1=3 modulo 4. The block equation gives x_1=4 modulo 9,
so x_1=31 modulo 36. Thus y=(115x_1+251)/36 is a positive integer
with y=106 modulo 115. Subsequent blocks satisfy
128y'=243y+115 eta, with eta=1 for M0 and eta=0 for M1. The first
original equation 128x_1=243n_0+b_0 is retained; this transformation
does not replace n_0 by a freely selected endpoint. The all-parity
consumer needs no such initial removal and starts at the actual n_0.
