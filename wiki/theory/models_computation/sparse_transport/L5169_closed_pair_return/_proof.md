---
name: theory/models_computation/sparse_transport/L5169_closed_pair_return/_proof
title: "Proof: an exactly guarded closed pair return"
desc: "Explicit paired words return X=3Y+2 to itself and retain the binary guard and the shifted ternary valuation."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Proof: an exactly guarded closed pair return

***

Put w=(Y+8)/2^k, z=9w and r=k-6. The guard states that w is odd
and 3^r w=1025 mod2048. In particular k>=7 and Y=-8 mod128.
After EOEEE on X and EEEOO on Y, the actual pair is

\[
(X_0,Y_0)=(2^{r+1}z-2,\ 2^{r+1}z-1).
\]

Set Z=3^r z. The X word next applies E O^r to reach Z-1,
then E EEOEOEO. The Y word next applies O^(r+1) to reach 3Z-1,
then E OEEOEEE. Direct substitution gives

\[
(X_1,Y_1)=(M+1,M),\qquad M=\frac{27Z+13}{256}.
\]

The guard gives Z=9+1024u with u odd; hence M=1+108u and
v2(M-1)=2. These congruences check all the displayed parities:
the long odd runs have their exact stated lengths, Z-1 has valuation
3, 3Z-1 has valuation 1, and the following divisions in both words
are integral with the required parities. The final EOO/OEE gives

\[
X'=\frac{9M+19}{8},\qquad
Y'=\frac{3M+1}{8}=\frac{3^kw+295}{2048}.
\]

This proves X'=3Y'+2 and the stated formula for Fk. Its integrality
also gives a converse. In
3^k(Y+8)+295*2^k, divisibility by 2^(k+11) forces the two
summands to have the same valuation, so v2(Y+8)=k. Dividing by 2^k
gives 3^k w=-295 mod2048. Since -295*3^-6=1025 mod2048,
this is exactly the guard. Conversely legality implies integral output,
whose affine expression is the displayed one, so the equivalence is exact.

There are k odd letters and k+11 letters in each word. Reducing the
formula for Y' modulo 9 gives Y'=5 mod9, so v3(Y'+1)=1.
For the shifted coordinates Z0=Y+8 and Z1=Y'+8, the exact identity is

\[
2^{11}Z_1-16679=3^k\frac{Z_0}{2^k}.
\]

If Z0 is a 3-unit, its right side has ternary valuation exactly k.
For k>=19 the coefficient 3^k/2^(k+11)>1 and the additive term
is positive, proving growth.

At equal advancing clocks a pair with h=1,B=2 therefore returns to
h=1,B=2. No actual aligned merger occurs inside the words: equal
integers would remain equal, contradicting X'=3Y'+2. This says nothing
about other clock offsets.

The words use literal 3,+1 arithmetic. At the guard, X=3*2^k*w-22.
After its initial E, the native 3x-1 or 5x+1 odd successor is odd,
whereas the third letter of WX is E. Thus these words do not supply
corresponding closed returns for those controls.
