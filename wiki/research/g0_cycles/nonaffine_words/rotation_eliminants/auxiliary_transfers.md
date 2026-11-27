---
name: research/g0_cycles/nonaffine_words/rotation_eliminants/auxiliary_transfers
desc: "Coprime-total theta coordinates and height moments retain admission but do not supply a source selector."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/rotation_eliminants/auxiliary_transfers

***

## Coprime total counts

For gcd(K,A)=1 choose aK+bA=1 and put theta=2^a m^b modulo
abs(2^A-m^K)>1. Then theta^K=2, theta^A=m, and

    C_m(W) == theta^(A(K-1)) sum_i theta^(K P_i-A i).

These identities follow by substituting the two unit powers. A Farey
neighbor AK'-KA'=epsilon in {1,-1} gives
theta=(m^K' 2^(-A'))^epsilon. The exact tests retain 4000 sampled
trials with their coprimality filter, not a claim that every trial is
eligible. The mechanical-word check covers 134548 words at m=3,5,
2<=K<60, K+1<=A<2K+floor(K/2)+3, every intercept and gcd(K,A)=1.
Its full-conductor conclusion also follows from
[[theory/g0_cycles/L11671_christoffel_conductor_transfer/_index|the one-letter block specialization]].

## Height moments

Use the epsilon=1 neighbor and D'=2^A'-m^K'. Define
h_i=(KP_i-Ai+(Ai mod K))/K, let r_i=Ai mod K, and set
eta_(r_i)=h_i-min_j h_j. With Y=theta^(-1)=2^A'/m^K', put
G(Y)=sum_r 2^eta_r Y^r and M_j=sum_r binom(r,j)2^eta_r. Expanding
Y=1+D'/m^K' gives the exact admission equivalence

    D | C_m(W)  iff
    D | sum_(j=0)^(K-1) D'^j m^(K'(K-1-j)) M_j.

The replay checks this on 1766 eligible words. Reindexing by r reads the
original cycle with stride K'; this is the already retained two-clock
reading, not an additional selector or a rank decrease. The formulas
are algebraic identities, and all source-coverage obligations persist.
