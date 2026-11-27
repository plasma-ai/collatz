---
name: theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_proof
title: "Exact coefficient-space certificates and full original prices"
desc: "Complete author argument with the arithmetic scope and missing quantitative inputs stated."
tags: []
sources: []
created: 2026-10-28T22:00:00Z
updated: 2026-10-28T22:00:00Z
---

# Exact coefficient-space certificates and full original prices

***

Put q=8/9, M=8n, C_j=sum_(a<j) epsilon_a and
Phi(h)=h(h-1)/2+C_(M+h)-C_M, for a binary word epsilon. Let
T_(i,k)=Y^Phi(i-k), 1<=i<=n, 0<=k<=2n. The local window consists of
indices 6n+1,...,9n-1. Set E=68n^2+46n and V=120n^2+75n+7.
For every integral polynomial kernel row R of degree at most K,
r=9^K R(q) is an actual integral original-kernel vector and
||r||_infinity<=9^K max_k ||R_k||_1. This is direct evaluation of each
coefficient; no gcd or image index is removed. Its full original price is
5||r||_infinity 3^E. A row's own degree may replace the common K.

The center word has epsilon_(8n)=1 and every other bit zero. The evidence
retains literal integral coefficient arrays, not numerical success records.
Its expensive order-six rows have distinct leading positions. Hence their
shifts through cutoff K=33 are independent, and the coefficient-space
dimension is sum_i(34-deg U_i)=60. A modular rank computation on the original
zero-one coefficient equations gives nullity at most 66. The retained V has
66 exact independent integer kernel rows, attaining that bound. Smith
invariants all equal to one certify that V spans the full integral kernel.

The retained 6 by 66 matrix C has rank six and entries at most three in
absolute value. A unimodular Hermite transform of C transpose supplies its
full integer kernel. Every resulting row after multiplication by V has zero
remainder on division by U over Q[Y]. This proves containment in the repaired
module. Both degree-33 rational spaces have dimension 60, so they agree;
primitivity of V and the exact integer kernel of C prove saturation without
an assumed unit image index. The dimension-six discrepancy cannot be dropped.

The seven selected small rows are checked directly against the same module,
the original T equations and their own complete homogenizations
9^(deg R)R(8/9). Their maximum coordinate coefficient height is six and their
values have rank seven. The evidence checks

    2^350 * 5 max||r|| 3^E < 2^V.

For the expensive basis it checks the reverse strict inequality even after
multiplying 2^V by 2^222. Thus the particular basis is unpaid, while the
same coefficient space contains the displayed paid family. The order-five
fixture similarly has coefficient height at most four and margin above 246.

For both paid fixtures, compute C_j from the whole prefix starting at zero,
t=q^(8n)z and S_m=sum_(j=0)^m q^(binom(j,2)+C_j)z^j. The original pair is

    A=3^E sum_k r_k t^k S_(8n-k),  B=3^E sum_k r_k t^k.

The replay checks both integers, their full height bound and pair rank two.
The centers at different orders are finite test words, not a claimed single
infinite source. No actual-H2 or arbitrary-no33 conclusion follows.

A general reduced module admits the same rational coefficient-space
construction. This gives an exact procedure, not a uniform bound for its
last required evaluated directions. Small quotient rank alone is not a
height estimate; the algorithmic example is not a lower bound on a minimum.

**Standing.** Author-recorded. No independent examination or uniform conclusion beyond the stated claim is asserted.

The separate order-six Thue-Morse fixture uses epsilon_j=popcount(j) modulo
two at every index from zero. The replay reconstructs its Phi and all C_j,
then checks the same full original pairs, evaluated rank seven, pair rank
two and complete margin above 202 bits. Its positive finite price is not a
uniform assertion about that infinite word.
