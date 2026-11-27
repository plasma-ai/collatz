---
name: theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_proof
title: "Proof of L13004"
desc: "Complete author-recorded proof of L13004, with the finite and source-conditioned scopes separated."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:18:36Z
---

# Proof of L13004

***

Write non6(z)=|z|/(2^v2(z)3^v3(z)) for nonzero integers. The positive sizes
R,S,|R-S| form x+w=z, z=H, and are pairwise coprime. If z is prime to6,
then rho>=1. If both2 and3 divide z, x,w are prime to6 and
rho>=xw/z>=1/2. Thus exactly one native prime p divides z. If the other
prime p' divides neither x nor w, the same lower bound applies. Exchange
x,w if necessary and write

    z=p^a z0, x=p'^b x0, w prime to6,
    p^a z0=p'^b x0+w, rho=x0*w/p^a.

The positive integers x0,z0 are coprime and prime to6. Hence

    |p'^b/p^a-z0/x0|=rho/x0^2<1/(2x0^2).

The elementary continued-fraction criterion puts z0/x0 among the principal
convergents. It is nonterminal because w>0. The exact error formula, with
next partial quotient c, gives rho>1/(c+2), hence c>1/rho-2. On taking a
reciprocal, the positive numerator z0 excludes the zero convergent, so c
remains non-leading for the ratio greater than1. Both native powers divide
coordinates bounded by H.

For a paid local pair y=N/a,y'=N'/a', primitive reduction gives
H<=max(N'a,Na')<=2X^4 and rho<=2X^(-1/16). Put

    Phi_k=max non-leading CF quotient of max(2^a/3^b,3^b/2^a),
    a,b>=1, 2^a,3^b<=2^(4k+5).

For X in[2^k,2^(k+1)), k>=33, the preceding lemma applies and requires

    Phi_k>2^(k/16)/2-2.

The exact scanner enumerates every positive a<=2405 and b with3^b<=2^2405,
computes Euclidean quotients, and groups a pair in the least bucket k satisfying
the displayed power bound. Running maxima over buckets are therefore Phi_k
for0<=k<=600. There are3648385 pairs. A separate Python enumeration checks
all6363 pairs in the101-bit domain and its25 buckets. No saved maximum is an
input to either enumeration. In the full domain the exact integer test

    (2(Phi_k+2))^16<=2^k

holds for k=429,...,444 and450,...,600, and only these k>=33 up to600.
This proves the two stated empty intervals. The arithmetic implementation is
retained in `evidence/util/cf_scan.c` and its output is checked by
`evidence/util/audit_certificate.py`. The computation and mathematical reduction
are author evidence, not independent verification.

For the glide estimate let the same original have local value N/a at t.
At t' its leading is at least2^L/N, since only the numerator's binary content
can cancel the factor2^L. Thus

    2^L<=N a_t'<=2X^(5/2) X_t'^(3/2)
         <=2(X+1)^4 (3/2)^(3L/2).

The last inequality uses T(x)+1<=(3/2)(x+1) for positive ordinary x.
Taking base-two logarithms proves the time bound; applying the same one-step
upper bound proves the height bound. The constants are positive because
32/27>1. Safe numerical upper coefficients are

    L<=32.64log_2(X+1)+8.16,
    log_2(X_t'+1)<=20.1log_2(X+1)+4.8.

The exact integer inequalities3^306<2^485 and3^653<2^1035 certify these upward
roundings. There is no assumption of payment at intervening cuts.

The CF algebra has native-prime analogues. The numerical2,3 windows have not
been established for2,5; three's positive expiry uses32/27 whereas five would
use32/125. Actual ordinary positive states enter the glide estimate. No H2
or global leastness enters the CF bound, so it supplies neither acquisition
nor an actual-source exit.
