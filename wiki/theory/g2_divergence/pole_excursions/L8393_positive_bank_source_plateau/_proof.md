---
name: theory/g2_divergence/pole_excursions/L8393_positive_bank_source_plateau/_proof
title: "The saturated positive bank has an ordinary-source plateau: proof"
desc: "Exact argument with ordinary guards, controls, and limitations."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-27T21:49:07Z
---

# The saturated positive bank has an ordinary-source plateau: proof

***

For n>1, any nonzero nonnegative pair in the congruence kernel satisfies
an+b=kQ for an integer k>=1, so a+b>=kQ/n. At k=1 the smallest height
uses a=floor(Q/n), b=Q mod n and is less than Q/n+n. Since Q>n^2,
every k>=2 gives greater height. The n=1 case is immediate: the height
is kQ. Writing Q=qn+r, 0<=r<n, gives n(q+r)=Q+(n-1)r,
hence Q<=nH<Q+n^2 and the stated limiting quality.

For the strict primitive cone, at k=1 the pair is primitive precisely
when gcd(a,Q)=1, equivalently a is odd. Positivity imposes an<Q.
Choose the largest such odd a. Then 0<b=Q-an<=2n and
n(a+b)=Q+(n-1)b<Q+2n^2. When Q>2n^2 this is less than 2Q,
whereas every k>=2 has n(a+b)>=2Q. For n=1 all k=1 pairs have
the same height Q, and the stated choice is still optimal.

This result concerns the full nonnegative congruence kernel, not rows
required to arise from literal ordinary orbit operations. Extra
word-structure restrictions are not classified. Signed saturation also
contains the zero-evaluating row (1,-n) once Q>n, so it loses the
nonvanishing supplied by strictly negative centers. The positive cone
avoids that zero but has the exact plateau just proved.
The algebra is independent of the Collatz multiplier; it has cousins
and supplies no source-contraction identity on its own.
