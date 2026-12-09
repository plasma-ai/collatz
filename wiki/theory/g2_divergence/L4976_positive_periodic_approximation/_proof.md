---
name: theory/g2_divergence/L4976_positive_periodic_approximation/_proof
title: "Positive integers and growing periodic parity approximants - proof"
desc: |
  Agreement with a negative eventually periodic parity point is bounded by its ordinary positive numerator.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-12-09T08:21:53Z
---

# Positive integers and growing periodic parity approximants - proof

***

This proves [[theory/g2_divergence/L4976_positive_periodic_approximation/_index|L4976 at its stated scope]].

For a finite binary parity word Y of length n and m ones at positions
k_0<...<k_(m-1), put S_Y=sum_i3^(m-1-i)2^k_i. Direct iteration of the
shortcut map along that branch gives T^n(x)=(3^m x+S_Y)/2^n.

Let V be nonempty with3^m>2^n and let U be any finite binary word.
The rational periodic branch point is x_V=-S_V/(3^m-2^n)<0, and the
eventually periodic point with parity UV^infinity is
x_W=(2^|U|x_V-S_U)/3^m(U)=-A/D, where
D=3^m(U)(3^m-2^n) is odd and A is a positive integer.
These rational points have the stated2-adic itineraries: the parity word of
length L determines a unique residue modulo2^L. This follows inductively
because its two possible extensions split the cylinder into its two lifts
modulo2^(L+1); the odd branch multiplier3 is invertible modulo every power
of two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The fixed-point and inverse-branch formulas select those residues.

If a positive integer N agrees with W for L bits, it follows that
ND+A is divisible by2^L. Positivity makes ND+A strictly positive. Hence

```text
2^L <= ND+A = D(N+|x_W|).
```

When W is a concatenation of110 and1110 from a block start, its positive
real series sigma(W)=-x_W=sum_i2^k_i3^(-i-1) converges. The two block maps
on its tail value are A_2(t)=1+(4/9)(2t-1) and
A_3(t)=1+(8/27)(2t-1). They preserve[19/11,5], contract, and their
fixed extrema are19/11 and5. Thus |x_W|<=5 and
L<=log2(N+5)+(m(U)+m)log2(3).

This bounds only agreement with these particular rational approximants.
There is no proved dichotomy forcing a general P5 parity word to have a
forbidden repetition. No Subspace-Theorem premise is used.

For3x-1 the growing periodic point for110 is+5, giving the positive
cycle5->7->10->5. Then ND-A can be zero, so the positivity argument fails
as required. For5x+1 growing periodic points are negative too; the analogous
repetition bound is valid but excludes no general nonperiodic orbit.
The evidence tests all411 growing parity words of length at most10 and
every1<=N<2^11, checking both actual parity and congruence. The equality
case N=2^L-5 against(110)^infinity shows the main bound can be sharp.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
