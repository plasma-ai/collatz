---
name: theory/models_computation/annular_gluing/L9284_paid_prefix_families/_proof
title: "Proof of the paid prefix families"
desc: "Parameterized joint inequalities for the linear window, renewed-burst and 112 families, and repeated mixed periods."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Proof of the paid prefix families

***

Use the original data of
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]], and abbreviate
G_t=t+8(j(n_t)-j(m)), S_t=2^A_t*n_t/3^t, x_t=2^A_t/3^t.
It suffices to prove G_t+S_t+x_t<=10m. Upward annular steps for the
positive odd 3n+1 map are skip-free, so G_t<=9t. This fact is not assumed
for native five.

## A linear censored first excursion

Suppose m>=41 and n_s>=m through t<=floor(7m/5). Then

\[
S_t=m\prod_{s<t}\left(1+\frac1{3n_s}\right)
\le m e^{t/(3m)}\le m e^{7/15}<8m/5,
\qquad x_t<8/5.
\]

The last strict bound follows, for example, from the degree-four Taylor
sum for exp(7/15) plus the geometric tail bound
((7/15)^5/5!)/(1-(7/15)/6), which is less than 8/5 by exact rational
arithmetic. Also n_(s+1)<=62n_s/41, and
62^5=916132832<926849608=8*41^5. Therefore
j(n_t)-j(m)<=ceil(3t/5), and

\[
G_t+S_t+x_t < (29/5)t+32/5+8m/5+8/5
\le (243/25)m+8\le10m.
\]

The retained exact check covers all 19 odd originals 3<=m<41, only until
their first smaller value and only through floor(7m/5). m=1 is terminal.
No distinct-state or cycle-exclusion assumption enters this argument. It
funds the specified window; it does not force a descent within it.

## Renewed bursts

Let m=(2^(6k+2)-13)/9, k>=1. Its initial valuation word is
1,2,1^(6k-2). At t=6k direct composition gives

\[
n_t=2\,3^{6k-2}-1,\quad A_t=6k+1,\quad
x_t=2^{6k+1}/3^{6k},\quad S_t-m=13/9-x_t.
\]

The next valuations are 2 and 2+v2(k). Indeed
v2(3^(6k)-1)=3+v2(k), so

\[
n_{6k+1}=(3^{6k-1}-1)/2,\quad
n_{6k+2}=(3^{6k}-1)/2^{3+v_2(k)},\quad
A_{6k+2}=6k+5+v_2(k),\quad
S_{6k+2}-m=13/9-(2/9)x_{6k}.
\]

For the valuation identity, apply the elementary even-exponent factorization
to 3^(6k)=(3^6)^k: v2(3^6-1)=3 and v2(3^6+1)=1, giving 3+v2(k).
All x_s through T=6k+2 are at most 1. The only extra endpoint requiring a
bound is x_T=(32/9)2^v2(k)(64/729)^k; use 2^v2(k)<=k and that
k(64/729)^k decreases for k>=1. Monotonicity gives S_s<m+13/9 throughout.
Also m>=6k+4=T+2, first at k=1 and then by the exponential increase of m.
Consequently

\[
G_s+S_s+x_s < 9T+m+22/9 <10m\qquad(0\le s\le T).
\]

This pays the entire initial burst and two following steps. It says nothing
about the later trajectory from the new endpoint.

## Literal 112 repetitions

The block 112 has length 3, total valuation 4 and carry 19. If an actual
positive odd m realizes r repetitions, composition and endpoint oddness give

\[
2^{4r+1}\mid 11m+19,\qquad
S_{3r}-m=\frac{19}{11}\left(1-(16/27)^r\right).
\]

Every x prefix is at most 1. For r=1, the source is 7 modulo 32. For
r>=2, positivity and the divisibility give
m>=(2^(4r+1)-19)/11>=3r+2; the latter elementary inequality starts at
r=2 and is preserved by increasing r. Thus m>=3r+2 for all r>=1, and

\[
G_t+S_t+x_t<27r+m+30/11<10m\qquad(0\le t\le3r).
\]

The same proof applies to every positive lift of the exact source residue.
It does not replace a fixed original with different residues at successive
depths.

## Arbitrarily mixed periods repeated at least twice

A two-step block 12 or 21 has total valuation 3 and carry b=5 or 7:
8n_next=9n+b. For a word u of ell such blocks, write p=9^ell, q=8^ell,
d=p-q and q*n_next=p*n+C. Then d and C are odd and 5d<=C<=7d.
If m realizes u^k with k>=2, its final odd endpoint satisfies

\[
p^k(dm+C)=q^k(dn_{2\ell k}+C).
\]

The last parenthesis is even. Hence 2q^k divides the positive integer
dm+C, and

\[
m+7\ge\frac{2q^k}{d}>
\frac{2\,8^{\ell k}}{9^\ell}>2^{\ell k}.
\]

The last comparison uses 4^k>9. Let R=ell k. Any nonempty word of these
blocks has m>=9. Together with m+7>=2^R this implies m>=2R+1: use m>=9
for R<=4 and 2^R-7>=2R+1 for R>=4.

At block endpoints x_(2i)=(8/9)^i. Each block adds b_i*x_(2i)/9 to S,
so S_t<m+7 at every endpoint, and also at the intermediate points by
monotonicity. Every x_t<=4/3. Thus, throughout u^k,

\[
G_t+S_t+x_t<18R+m+25/3<10m.
\]

The original m and its bank remain fixed at every internal exchange. The
argument permits an arbitrary mixed period and an arbitrary number of
repetitions at least two. It does not cover general nonperiodic switching
or reuse the same source-bit allowance after interruptions.

## Warrant and control scope

These are author-recorded proofs. The evidence checks the 19 finite small
originals, renewed bursts at k=1..24, literal 112 at r=1..32, and all mixed
periods of 1..7 blocks repeated 2..6 times. The general parameter ranges
are justified by the algebra above, not by the samples.

Positive integer divisibility is essential in the repetition arguments.
For the native 3n-1 cycle through 5, the 12 block instead has d=1,C=-5,
so dm+C=0 and no lower bound follows. For the native-five cycles p<q,
so the positive-d argument is unavailable. Finite analytic windows alone
are not claimed to distinguish all integral paths from rational shadows.
