---
name: subbarao_2026_prediction_at_nine_eighths/prediction
title: "Equality, complementation and the next bit"
desc: |
  Divisibility recognizes repeated words, with a
  second test for complementation. A repeated memory
  state limits the length of a correct prediction run.
tags: []
sources: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# Equality, complementation and the next bit

[[subbarao_2026_prediction_at_nine_eighths/_index|Source digest]]

***

**Read status: claims checked.**

For the recurrence $8h_{i+1}=9h_i+s_i$ with bits $s_i$,
§5 uses the shift $L$ on the two sequences. If
$C(L)s=d$ on $k$ successive positions beginning at $t$,
then $8^k$ divides $(C(L)h)_t+d$. Indeed the latter
quantities satisfy the homogeneous equation at those
positions. A zero dividend is possible.

For two starts $i<j$, §6 tests divisibility by $8^k$
of $h_j-h_i$ and $h_j+h_i+1$ for agreement and
complementation on $k$ positions. The difference of
bits and the sum of bits minus one belong to
$\{-1,0,1\}$. Divisibility by eight therefore forces
the required relation at the first bit. A step then
removes one power of eight. The height bound
$h_j+1\le(h_0+1)(9/8)^j$ excludes both kinds of
coincidence for sufficiently early starts in §7.

Take a memory rule using $m$ bits and let $J=T+2^m$.
For $J+k\le n$ and $2(h_0+1)9^J\le8^{J+k}$,
§8, equation (9), rules out correct continuation on
every eligible history in $[T,n)$. Two of the starts
$T,\ldots,J$ would agree for $k$ digits. Agreement
alone suffices, so the factor two used to cover both
kinds of coincidence can be removed. The finite bound
requires that the predicted digit and its whole memory
window are present.
